from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.contrib.auth.models import User
from .models import Issue, Category, StatusUpdate, Notification
from .forms import IssueForm
import json


# ── Home Page ──
@login_required
def home_view(request):
    recent_issues = Issue.objects.all()[:6]
    total_issues = Issue.objects.count()
    resolved_issues = Issue.objects.filter(status='resolved').count()
    pending_issues = Issue.objects.filter(status='pending').count()
    in_progress_issues = Issue.objects.filter(status='in_progress').count()

    context = {
        'recent_issues': recent_issues,
        'total_issues': total_issues,
        'resolved_issues': resolved_issues,
        'pending_issues': pending_issues,
        'in_progress_issues': in_progress_issues,
    }
    return render(request, 'issues/home.html', context)


# ── Report Issue ──
@login_required
def report_issue_view(request):
    if request.method == 'POST':
        form = IssueForm(request.POST, request.FILES)
        if form.is_valid():
            issue = form.save(commit=False)
            issue.reported_by = request.user
            issue.status = 'pending'
            issue.approval_status = 'pending'
            issue.save()
            messages.success(request, '✅ Issue reported successfully!')
            return redirect('issues:my_issues')
        else:
            messages.error(request, '❌ Please fix the errors below!')
    else:
        form = IssueForm()
    return render(request, 'issues/report_issue.html', {'form': form})


# ── My Issues ──
@login_required
def my_issues_view(request):
    issues = Issue.objects.filter(reported_by=request.user)
    status_filter = request.GET.get('status', '')
    if status_filter:
        issues = issues.filter(status=status_filter)

    context = {
        'issues': issues,
        'status_filter': status_filter,
        'total': Issue.objects.filter(reported_by=request.user).count(),
        'pending': Issue.objects.filter(
            reported_by=request.user, status='pending').count(),
        'in_progress': Issue.objects.filter(
            reported_by=request.user, status='in_progress').count(),
        'resolved': Issue.objects.filter(
            reported_by=request.user, status='resolved').count(),
    }
    return render(request, 'issues/my_issues.html', context)


# ── Issue Detail ──
@login_required
def issue_detail_view(request, issue_id):
    issue = get_object_or_404(Issue, id=issue_id)
    status_updates = issue.status_updates.all().order_by('-timestamp')
    context = {
        'issue': issue,
        'status_updates': status_updates,
    }
    return render(request, 'issues/issue_detail.html', context)


# ── Delete Issue ──
@login_required
def delete_issue_view(request, issue_id):
    issue = get_object_or_404(Issue, id=issue_id, reported_by=request.user)

    if issue.status != 'pending':
        messages.error(
            request,
            '❌ You can only delete Pending issues!'
        )
        return redirect('issues:issue_detail', issue_id=issue_id)

    if request.method == 'POST':
        issue.delete()
        messages.success(request, '✅ Issue deleted successfully!')
        return redirect('issues:my_issues')

    return render(request, 'issues/delete_issue.html', {'issue': issue})


# ── Citizen Dashboard ──
@login_required
def dashboard_view(request):
    user = request.user
    my_issues = Issue.objects.filter(reported_by=user)

    context = {
        'user': user,
        'total': my_issues.count(),
        'pending': my_issues.filter(status='pending').count(),
        'in_progress': my_issues.filter(status='in_progress').count(),
        'resolved': my_issues.filter(status='resolved').count(),
        'recent_issues': my_issues[:5],
    }
    return render(request, 'issues/citizen_dashboard.html', context)


# ── Edit Profile ──
@login_required
def edit_profile_view(request):
    if request.method == 'POST':
        user = request.user
        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        email = request.POST.get('email', '').strip()

        if not first_name.isalpha():
            messages.error(request, '❌ First name must contain only letters!')
            return render(request, 'issues/edit_profile.html')

        if not last_name.isalpha():
            messages.error(request, '❌ Last name must contain only letters!')
            return render(request, 'issues/edit_profile.html')

        if User.objects.filter(email=email).exclude(id=user.id).exists():
            messages.error(
                request,
                '❌ This email is already used by another account!'
            )
            return render(request, 'issues/edit_profile.html')

        user.first_name = first_name.capitalize()
        user.last_name = last_name.capitalize()
        user.email = email.lower()
        user.save()

        messages.success(request, '✅ Profile updated successfully!')
        return redirect('issues:dashboard')

    return render(request, 'issues/edit_profile.html')


# ── Map View ──
@login_required
def map_view(request):
    issues = Issue.objects.all()

    issues_data = []
    for issue in issues:
        if issue.latitude and issue.longitude:
            issues_data.append({
                'id': issue.id,
                'title': issue.title,
                'category': str(issue.category),
                'status': issue.status,
                'description': issue.description[:100],
                'reported_by': issue.reported_by.username,
                'lat': float(issue.latitude),
                'lng': float(issue.longitude),
                'date': issue.created_at.strftime('%b %d, %Y'),
            })

    context = {
        'issues_json': json.dumps(issues_data),
        'total': issues.count(),
        'pending': issues.filter(status='pending').count(),
        'in_progress': issues.filter(status='in_progress').count(),
        'resolved': issues.filter(status='resolved').count(),
    }
    return render(request, 'issues/map_view.html', context)


# ── Staff Check ──
def is_staff(user):
    return user.is_staff or user.is_superuser


# ── Authority Dashboard ──
@login_required
@user_passes_test(is_staff)
def authority_dashboard_view(request):
    all_issues = Issue.objects.all()

    status_filter = request.GET.get('status', '')
    category_filter = request.GET.get('category', '')
    search = request.GET.get('search', '')

    filtered_issues = all_issues

    if status_filter:
        filtered_issues = filtered_issues.filter(status=status_filter)
    if category_filter:
        filtered_issues = filtered_issues.filter(category__id=category_filter)
    if search:
        filtered_issues = filtered_issues.filter(title__icontains=search)

    categories = Category.objects.all()

    context = {
        'issues': filtered_issues,
        'categories': categories,
        'status_filter': status_filter,
        'category_filter': category_filter,
        'search': search,
        'total': all_issues.count(),
        'pending': all_issues.filter(status='pending').count(),
        'in_progress': all_issues.filter(status='in_progress').count(),
        'resolved': all_issues.filter(status='resolved').count(),
        'recent_updates': StatusUpdate.objects.all().order_by('-timestamp')[:5],
    }
    return render(request, 'issues/authority_dashboard.html', context)


# ── Update Issue Status ──
@login_required
@user_passes_test(is_staff)
def update_issue_status_view(request, issue_id):
    issue = get_object_or_404(Issue, id=issue_id)

    if request.method == 'POST':
        new_status = request.POST.get('status')
        note = request.POST.get('note', '')

        valid_statuses = ['pending', 'in_progress', 'resolved']
        if new_status not in valid_statuses:
            messages.error(request, '❌ Invalid status!')
            return redirect('issues:authority_dashboard')

        old_status = issue.status
        issue.status = new_status
        issue.save()

        # Save status history + resolution photo
        status_update = StatusUpdate.objects.create(
            issue=issue,
            updated_by=request.user,
            new_status=new_status,
            note=note
        )

        # ── Resolution Photo Save (NEW!) ──
        if 'resolution_photo' in request.FILES:
            status_update.resolution_photo = request.FILES['resolution_photo']
            status_update.save()

        # ── Notify Citizen ──
        status_emoji = {
            'pending': '🔴',
            'in_progress': '🟡',
            'resolved': '🟢'
        }
        emoji = status_emoji.get(new_status, '📋')

        notification_message = (
            f"{emoji} Your issue '{issue.title}' status has been "
            f"updated to {new_status.replace('_', ' ').upper()}!"
        )
        if note:
            notification_message += f" Note: {note}"

        Notification.objects.create(
            user=issue.reported_by,
            issue=issue,
            message=notification_message
        )

        messages.success(
            request,
            f'✅ Status updated to {new_status}! Citizen notified!'
        )
        return redirect('issues:authority_issue_detail', issue_id=issue_id)

    return redirect('issues:authority_dashboard')


# ── Authority Issue Detail ──
@login_required
@user_passes_test(is_staff)
def approve_issue_view(request, issue_id):
    issue = get_object_or_404(Issue, id=issue_id)

    issue.approval_status = 'approved'
    issue.save()

    messages.success(request, "✅ Issue approved successfully!")

    return redirect('issues:authority_dashboard')


@login_required
@user_passes_test(is_staff)
def reject_issue_view(request, issue_id):
    issue = get_object_or_404(Issue, id=issue_id)

    issue.approval_status = 'rejected'
    issue.save()

    messages.success(request, "❌ Issue rejected!")

    return redirect('issues:authority_dashboard')

@login_required
@user_passes_test(is_staff)
def authority_issue_detail_view(request, issue_id):
    issue = get_object_or_404(Issue, id=issue_id)
    status_updates = issue.status_updates.all().order_by('-timestamp')

    context = {
        'issue': issue,
        'status_updates': status_updates,
    }
    return render(request, 'issues/authority_issue_detail.html', context)


# ── Notifications List ──
@login_required
def notifications_view(request):
    notifications = Notification.objects.filter(user=request.user)
    unread_count = notifications.filter(is_read=False).count()

    notifications.filter(is_read=False).update(is_read=True)

    context = {
        'notifications': notifications,
        'unread_count': unread_count,
    }
    return render(request, 'issues/notifications.html', context)


# ── Mark Single Notification as Read ──
@login_required
def mark_notification_read_view(request, notification_id):
    notification = get_object_or_404(
        Notification,
        id=notification_id,
        user=request.user
    )
    notification.is_read = True
    notification.save()
    return redirect('issues:notifications')


# ── Clear All Notifications ──
@login_required
def clear_notifications_view(request):
    Notification.objects.filter(user=request.user).delete()
    messages.success(request, '✅ All notifications cleared!')
    return redirect('issues:notifications')


# ── Custom 404 ──
def custom_404(request, exception):
    return render(request, '404.html', status=404)
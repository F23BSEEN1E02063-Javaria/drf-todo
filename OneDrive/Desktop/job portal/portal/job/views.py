from django.shortcuts import render, redirect
from .models import Job, Application
from account.models import Profile
from django.contrib.auth.decorators import login_required, user_passes_test
# Create your views here.

def employer_required(user):
    return hasattr(user, 'profile') and user.profile.role == 'employer'

def candidate_required(user):
    return hasattr(user, 'profile') and user.profile.role == 'candidate'



def job_list(request):
    jobs=Job.objects.all()
    location=request.GET.get('location')
    job_type=request.GET.get('job_type')
    if location:
        jobs=jobs.filter(location__icontains=location)
    if job_type:
        jobs=jobs.filter(job_type__icontains=job_type)
        
    return render(request,'job_list.html',{'jobs':jobs})


@login_required
@user_passes_test(employer_required)
def post_job(request):
    if request.method == "POST":  # Form submitted
        title = request.POST.get("title")
        description = request.POST.get("description")
        location = request.POST.get("location")
        job_type = request.POST.get("job_type")
        salary = request.POST.get("salary")
        experience = request.POST.get("experience_required")

        Job.objects.create(
            employer=request.user,
            title=title,
            description=description,
            location=location,
            job_type=job_type,
            salary=salary,
            experience_required=experience
        )
        return redirect('job_list')
    return render(request, 'post_job.html')  # GET request shows empty form


@login_required
@user_passes_test(candidate_required)
def apply_job(request, job_id):
    job = Job.objects.get(id=job_id)

    if request.method == "POST":
        resume = request.FILES.get("resume")  # file upload

        Application.objects.create(
            job=job,
            candidate=request.user,
            resume=resume
        )
        return redirect('job_list')

    return render(request, 'apply_job.html', {'job': job})



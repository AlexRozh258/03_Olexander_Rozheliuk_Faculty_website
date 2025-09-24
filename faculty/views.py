from django.shortcuts import render
from django.views.generic import TemplateView, ListView, DetailView
from .models import HomePage, Program, Department

class HomePageView(TemplateView):
    template_name = "faculty/home.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['home'] = HomePage.objects.first()
        return ctx

class ProgramListView(ListView):
    model = Program
    template_name = "faculty/program_list.html"
    context_object_name = "programs"

class ProgramDetailView(DetailView):
    model = Program
    template_name = "faculty/program_detail.html"

class DepartmentListView(ListView):
    model = Department
    template_name = "faculty/department_list.html"
    context_object_name = "departments"

class DepartmentDetailView(DetailView):
    model = Department
    template_name = "faculty/department_detail.html"

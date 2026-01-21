from django.urls import path,include
from .import views
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('employee' , views.EmployeeViewset, basename='employee')

urlpatterns = [
    
    path('students/', views.studentsViews),
    path('students/<int:pk>/', views.studentDetailView),
    
    
    #as_view() - used becoz we are telling the url to treat the class based views as a view
    # path('employees/', views.Employees.as_view()),
    #  path('employees/<int:pk>/', views.EmployeeDetail.as_view()),
      
    path('',include(router.urls)),
    
  path('blogs/',views.BlogsView.as_view()),
    path('comments/', views.CommentsView.as_view()),
    
#     path('blogs/<int:pk>',views.BlogDetailView.as_view()),
#     path('comments/<int:pk>', views.CommentDetailView.as_view()),
 ]
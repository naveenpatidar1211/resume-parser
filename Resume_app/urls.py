from django.contrib import admin
from django.urls import path
from.import views
# from .views import CustomLogoutView
# from .views import GoogleAuthView, GoogleAuthCallbackView

urlpatterns = [
  path('register/',views.RegisterView.as_view()),
  path('upload/',views.UploadResume.as_view()),
  path('download/<int:pk>',views.DownloadResume.as_view()),
  path('userresume/',views.User_Resume_View.as_view()),
  path('downloadgerman/<int:pk>',views.Download_resume_germany.as_view()),
  path('google/', views.google, name='google'),
  path('google_auth/', views.authorization, name='google_auth'),
  path('subscribe',views.Subscription_view.as_view(),name='subscribe'),
  path('essential',views.CreactStripeCheckoutSessionEssential.as_view(),name='essential'),
  path('pro',views.CreactStripeCheckoutSessionPro.as_view(),name='pro'),
  path('ultimate',views.CreactStripeCheckoutSessionUltimate.as_view(),name='ultimate'),
  path('webhook/',views.stripe_webhook_view,name='webhook'),
  path('getlogo',views.userlogowebsiteget.as_view(),name='getlogo')
  # path('hello',views.handle_checkout_session,name= 'hello'),
  # path('config/',views.get_publishable_key,name ='config'),


  # path('essential/',views.create_checkout_session_essential,name='essential'),
  # path('pro/',views.create_checkout_session_pro,name = 'pro'),
  # path('ultimate', views.create_checkout_session_ultimate, name='ultimate'),
  # path('upgrade', views.upgrademember, name='upgrade'),
  # path('downgrade',views.downgrademember,name= 'downgrade'),
  # path('updown',views.upgraddowngrade,name ='updown'),

  # path('webhook', views.stripe_webhook, name='webhook'),
  # path('plan',views.handle_upgrade_downgrade_plan,name= 'plan'),
  # path('session',views.handle_checkout_session,name ='session')
]
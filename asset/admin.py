from django.contrib import admin
from .models import AssetAssessment, AssessmentQuestion, AssessmentAnswer

@admin.register(AssetAssessment)
class AssetAssessmentAdmin(admin.ModelAdmin):
    list_display = ['user', 'assessment_type', 'total_score', 'financial_literacy_score', 'risk_management_score', 'investment_knowledge_score', 'created_at']
    list_filter = ['assessment_type', 'created_at']
    search_fields = ['user__username']
    ordering = ['-created_at']
    
    fieldsets = (
        ('기본 정보', {
            'fields': ('user', 'assessment_type', 'created_at', 'updated_at')
        }),
        ('점수', {
            'fields': ('total_score', 'financial_literacy_score', 'risk_management_score', 'investment_knowledge_score')
        }),
        ('피드백', {
            'fields': ('feedback', 'recommendations')
        }),
    )
    
    readonly_fields = ['created_at', 'updated_at']

@admin.register(AssessmentQuestion)
class AssessmentQuestionAdmin(admin.ModelAdmin):
    list_display = ['question_text', 'category', 'weight', 'order', 'is_active', 'created_at']
    list_filter = ['category', 'is_active', 'created_at']
    search_fields = ['question_text']
    ordering = ['order', 'id']
    
    fieldsets = (
        ('질문 정보', {
            'fields': ('question_text', 'category', 'weight', 'order', 'is_active')
        }),
    )

@admin.register(AssessmentAnswer)
class AssessmentAnswerAdmin(admin.ModelAdmin):
    list_display = ['assessment', 'question', 'value', 'created_at']
    list_filter = ['value', 'created_at']
    search_fields = ['assessment__user__username', 'question__question_text']
    ordering = ['-created_at']
    
    fieldsets = (
        ('답변 정보', {
            'fields': ('assessment', 'question', 'value', 'created_at')
        }),
    )
    
    readonly_fields = ['created_at']
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User
from .models import AssetAssessment, AssessmentQuestion, AssessmentAnswer

def home(request):
    """자산 관리 역량 진단 홈페이지"""
    return render(request, 'asset/home.html')

@login_required
def start_assessment(request):
    """진단 시작 페이지"""
    if request.method == 'POST':
        assessment_type = request.POST.get('assessment_type', 'comprehensive')
        
        # 진단 생성
        assessment = AssetAssessment.objects.create(
            user=request.user,
            assessment_type=assessment_type
        )
        
        return redirect('asset:take_assessment', assessment_id=assessment.id)
    
    return render(request, 'asset/start_assessment.html')

@login_required
def take_assessment(request, assessment_id):
    """진단 진행 페이지"""
    assessment = get_object_or_404(AssetAssessment, id=assessment_id, user=request.user)
    
    if request.method == 'POST':
        # 답변 저장
        for key, value in request.POST.items():
            if key.startswith('question_'):
                question_id = key.split('_')[1]
                question = get_object_or_404(AssessmentQuestion, id=question_id)
                
                AssessmentAnswer.objects.update_or_create(
                    assessment=assessment,
                    question=question,
                    defaults={'value': int(value)}
                )
        
        # 점수 계산
        calculate_scores(assessment)
        
        return redirect('asset:assessment_result', assessment_id=assessment.id)
    
    # 진단 유형에 따른 질문 가져오기
    if assessment.assessment_type == 'basic':
        questions = AssessmentQuestion.objects.filter(
            is_active=True,
            category__in=['financial_literacy', 'risk_management']
        ).order_by('order')
    elif assessment.assessment_type == 'advanced':
        questions = AssessmentQuestion.objects.filter(
            is_active=True,
            category__in=['financial_literacy', 'risk_management', 'investment']
        ).order_by('order')
    else:  # comprehensive
        questions = AssessmentQuestion.objects.filter(is_active=True).order_by('order')
    
    return render(request, 'asset/take_assessment.html', {
        'assessment': assessment,
        'questions': questions
    })

@login_required
def assessment_result(request, assessment_id):
    """진단 결과 페이지"""
    assessment = get_object_or_404(AssetAssessment, id=assessment_id, user=request.user)
    
    return render(request, 'asset/assessment_result.html', {
        'assessment': assessment
    })

@login_required
def assessment_list(request):
    """진단 기록 목록"""
    assessments = AssetAssessment.objects.filter(user=request.user).order_by('-created_at')
    
    return render(request, 'asset/assessment_list.html', {
        'assessments': assessments
    })

def calculate_scores(assessment):
    """진단 점수 계산"""
    answers = assessment.answers.all()
    
    # 영역별 점수 계산
    financial_literacy_score = 0
    risk_management_score = 0
    investment_knowledge_score = 0
    
    financial_literacy_count = 0
    risk_management_count = 0
    investment_count = 0
    
    for answer in answers:
        weighted_score = answer.value * answer.question.weight
        if answer.question.category == 'financial_literacy':
            financial_literacy_score += weighted_score
            financial_literacy_count += answer.question.weight
        elif answer.question.category == 'risk_management':
            risk_management_score += weighted_score
            risk_management_count += answer.question.weight
        elif answer.question.category == 'investment':
            investment_knowledge_score += weighted_score
            investment_count += answer.question.weight
    
    # 평균 점수 계산 (100점 만점으로 변환)
    if financial_literacy_count > 0:
        financial_literacy_score = (financial_literacy_score / financial_literacy_count) * 20
    if risk_management_count > 0:
        risk_management_score = (risk_management_score / risk_management_count) * 20
    if investment_count > 0:
        investment_knowledge_score = (investment_knowledge_score / investment_count) * 20
    
    # 전체 점수 계산
    total_score = financial_literacy_score + risk_management_score + investment_knowledge_score
    
    # 점수 저장
    assessment.financial_literacy_score = int(financial_literacy_score)
    assessment.risk_management_score = int(risk_management_score)
    assessment.investment_knowledge_score = int(investment_knowledge_score)
    assessment.total_score = int(total_score)
    
    # 피드백 생성
    assessment.feedback = generate_feedback(assessment)
    assessment.recommendations = generate_recommendations(assessment)
    
    assessment.save()

def generate_feedback(assessment):
    """피드백 생성"""
    feedback = []
    
    if assessment.financial_literacy_score >= 80:
        feedback.append("재무 이해도가 우수합니다.")
    elif assessment.financial_literacy_score >= 60:
        feedback.append("재무 이해도가 양호합니다.")
    else:
        feedback.append("재무 이해도 개선이 필요합니다.")
    
    if assessment.risk_management_score >= 80:
        feedback.append("위험 관리 능력이 우수합니다.")
    elif assessment.risk_management_score >= 60:
        feedback.append("위험 관리 능력이 양호합니다.")
    else:
        feedback.append("위험 관리 능력 개선이 필요합니다.")
    
    if assessment.investment_knowledge_score >= 80:
        feedback.append("투자 지식이 우수합니다.")
    elif assessment.investment_knowledge_score >= 60:
        feedback.append("투자 지식이 양호합니다.")
    else:
        feedback.append("투자 지식 개선이 필요합니다.")
    
    return " ".join(feedback)

def generate_recommendations(assessment):
    """권장사항 생성"""
    recommendations = []
    
    if assessment.financial_literacy_score < 60:
        recommendations.append("재무 교육 프로그램 참여")
        recommendations.append("재무 관련 서적 및 자료 학습")
    
    if assessment.risk_management_score < 60:
        recommendations.append("보험 가입 현황 점검")
        recommendations.append("비상금 준비 계획 수립")
    
    if assessment.investment_knowledge_score < 60:
        recommendations.append("투자 교육 프로그램 참여")
        recommendations.append("투자 관련 정보 습득")
    
    return "\n".join([f"• {rec}" for rec in recommendations])
from django.core.management.base import BaseCommand
from asset.models import AssessmentQuestion

class Command(BaseCommand):
    help = 'Create initial assessment questions'

    def handle(self, *args, **options):
        questions_data = [
            # 금융 리터러시
            {
                'question_text': '복리 효과에 대해 이해하고 있습니까?',
                'category': 'financial_literacy',
                'weight': 2
            },
            {
                'question_text': '인플레이션이 자산에 미치는 영향을 알고 있습니까?',
                'category': 'financial_literacy',
                'weight': 2
            },
            {
                'question_text': '금리 변동이 투자에 미치는 영향을 이해하고 있습니까?',
                'category': 'financial_literacy',
                'weight': 2
            },
            {
                'question_text': '다양한 금융 상품의 특징을 알고 있습니까?',
                'category': 'financial_literacy',
                'weight': 1
            },
            {
                'question_text': '세금 절약 방법에 대해 알고 있습니까?',
                'category': 'financial_literacy',
                'weight': 1
            },
            
            # 위험 관리
            {
                'question_text': '비상금을 충분히 확보하고 있습니까?',
                'category': 'risk_management',
                'weight': 3
            },
            {
                'question_text': '보험 상품을 적절히 활용하고 있습니까?',
                'category': 'risk_management',
                'weight': 2
            },
            {
                'question_text': '투자 시 위험 분산을 고려하고 있습니까?',
                'category': 'risk_management',
                'weight': 2
            },
            {
                'question_text': '예상치 못한 지출에 대비하고 있습니까?',
                'category': 'risk_management',
                'weight': 2
            },
            {
                'question_text': '건강 관리에 충분히 투자하고 있습니까?',
                'category': 'risk_management',
                'weight': 1
            },
            
            # 투자 지식
            {
                'question_text': '주식과 채권의 차이점을 알고 있습니까?',
                'category': 'investment',
                'weight': 2
            },
            {
                'question_text': '포트폴리오 구성 원칙을 이해하고 있습니까?',
                'category': 'investment',
                'weight': 2
            },
            {
                'question_text': '투자 시 장기적 관점을 유지하고 있습니까?',
                'category': 'investment',
                'weight': 2
            },
            {
                'question_text': '투자 수익률을 현실적으로 기대하고 있습니까?',
                'category': 'investment',
                'weight': 1
            },
            {
                'question_text': '투자 관련 정보를 꾸준히 학습하고 있습니까?',
                'category': 'investment',
                'weight': 1
            },
            
            # 부채 관리
            {
                'question_text': '신용 관리에 신경 쓰고 있습니까?',
                'category': 'debt',
                'weight': 3
            },
            {
                'question_text': '부채 상환 계획을 체계적으로 수립하고 있습니까?',
                'category': 'debt',
                'weight': 2
            },
            {
                'question_text': '대출 금리를 비교하여 선택하고 있습니까?',
                'category': 'debt',
                'weight': 2
            },
            {
                'question_text': '부채 비율을 적절히 관리하고 있습니까?',
                'category': 'debt',
                'weight': 2
            },
            {
                'question_text': '신용카드 사용을 신중하게 하고 있습니까?',
                'category': 'debt',
                'weight': 1
            },
        ]
        
        created_count = 0
        for question_data in questions_data:
            question, created = AssessmentQuestion.objects.get_or_create(
                question_text=question_data['question_text'],
                defaults={
                    'category': question_data['category'],
                    'weight': question_data['weight'],
                    'is_active': True
                }
            )
            if created:
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f'Created question: {question.question_text[:50]}...')
                )
        
        self.stdout.write(
            self.style.SUCCESS(f'Successfully created {created_count} questions')
        )


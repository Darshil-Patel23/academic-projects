from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from quiz.models import Category, Quiz, Question, Choice, UserProfile


class Command(BaseCommand):
    help = 'Seeds the database with sample quiz data'

    def handle(self, *args, **options):
        self.stdout.write('🌱 Seeding QuizMaster database...')

        # Categories
        cats = [
            ('Science', '🔬', '#6366f1', 'Explore the wonders of science'),
            ('History', '📜', '#f59e0b', 'Journey through time'),
            ('Technology', '💻', '#10b981', 'The digital world'),
            ('Geography', '🌍', '#3b82f6', 'Know your world'),
            ('Sports', '⚽', '#ef4444', 'Athletic knowledge'),
            ('Movies', '🎬', '#8b5cf6', 'Silver screen trivia'),
        ]

        categories = {}
        for name, icon, color, desc in cats:
            cat, _ = Category.objects.get_or_create(
                name=name, defaults={'icon': icon, 'color': color, 'description': desc}
            )
            categories[name] = cat

        # Demo user
        if not User.objects.filter(username='demo').exists():
            demo_user = User.objects.create_user('demo', 'demo@quizmaster.com', 'demo1234')
            UserProfile.objects.create(user=demo_user)
            self.stdout.write('  ✅ Demo user created (username: demo, password: demo1234)')

        # ---- SCIENCE QUIZ ----
        quiz1, created = Quiz.objects.get_or_create(
            title='General Science Quiz',
            defaults={
                'description': 'Test your knowledge of basic science concepts covering physics, chemistry, and biology.',
                'category': categories['Science'],
                'difficulty': 'medium',
                'time_limit': 300,
                'pass_percentage': 60,
            }
        )
        if created:
            science_qs = [
                ('What is the chemical symbol for Gold?', [('Au', True), ('Ag', False), ('Go', False), ('Gd', False)], 'Gold\'s symbol Au comes from the Latin word Aurum.'),
                ('How many bones are in the adult human body?', [('206', True), ('198', False), ('215', False), ('225', False)], 'Babies are born with ~270 bones that fuse into 206 by adulthood.'),
                ('What planet is known as the Red Planet?', [('Mars', True), ('Jupiter', False), ('Venus', False), ('Saturn', False)], 'Mars appears red due to iron oxide (rust) on its surface.'),
                ('What is the speed of light?', [('~300,000 km/s', True), ('~150,000 km/s', False), ('~500,000 km/s', False), ('~100,000 km/s', False)], 'Light travels at approximately 299,792 km/s in a vacuum.'),
                ('Which gas is most abundant in Earth\'s atmosphere?', [('Nitrogen (78%)', True), ('Oxygen (21%)', False), ('Carbon Dioxide', False), ('Argon', False)], 'Nitrogen makes up about 78% of Earth\'s atmosphere.'),
                ('What is H₂O commonly known as?', [('Water', True), ('Hydrogen Peroxide', False), ('Ozone', False), ('Ammonia', False)], 'H₂O is the chemical formula for water.'),
                ('DNA stands for?', [('Deoxyribonucleic Acid', True), ('Diribonucleic Acid', False), ('Deoxyribose Nucleotide Acid', False), ('Double Nucleic Acid', False)], 'DNA carries the genetic instructions for living organisms.'),
            ]
            for i, (text, choices, explanation) in enumerate(science_qs):
                q = Question.objects.create(quiz=quiz1, text=text, order=i+1, explanation=explanation)
                for c_text, is_correct in choices:
                    Choice.objects.create(question=q, text=c_text, is_correct=is_correct)

        # ---- HISTORY QUIZ ----
        quiz2, created = Quiz.objects.get_or_create(
            title='World History Challenge',
            defaults={
                'description': 'Journey through time with questions about major historical events and civilizations.',
                'category': categories['History'],
                'difficulty': 'hard',
                'time_limit': 360,
                'pass_percentage': 60,
            }
        )
        if created:
            history_qs = [
                ('In which year did World War II end?', [('1945', True), ('1944', False), ('1946', False), ('1943', False)], 'WWII ended in 1945 with Germany\'s surrender in May and Japan\'s in September.'),
                ('Who was the first President of the United States?', [('George Washington', True), ('Abraham Lincoln', False), ('Thomas Jefferson', False), ('John Adams', False)], 'George Washington served as the first U.S. President from 1789 to 1797.'),
                ('The Great Wall of China was primarily built to protect against which group?', [('Mongol invasions', True), ('Japanese invasions', False), ('Persian invasions', False), ('Viking raids', False)], 'The wall was mainly built to defend against Mongol raids.'),
                ('Which ancient wonder of the world still stands today?', [('Great Pyramid of Giza', True), ('Hanging Gardens of Babylon', False), ('Colossus of Rhodes', False), ('Temple of Artemis', False)], 'The Great Pyramid of Giza is the only ancient wonder still largely intact.'),
                ('In which year did the Berlin Wall fall?', [('1989', True), ('1991', False), ('1987', False), ('1985', False)], 'The Berlin Wall fell on November 9, 1989, marking the end of the Cold War era.'),
            ]
            for i, (text, choices, explanation) in enumerate(history_qs):
                q = Question.objects.create(quiz=quiz2, text=text, order=i+1, explanation=explanation)
                for c_text, is_correct in choices:
                    Choice.objects.create(question=q, text=c_text, is_correct=is_correct)

        # ---- TECHNOLOGY QUIZ ----
        quiz3, created = Quiz.objects.get_or_create(
            title='Technology & Computing',
            defaults={
                'description': 'How well do you know the digital world? Test your tech knowledge here.',
                'category': categories['Technology'],
                'difficulty': 'easy',
                'time_limit': 240,
                'pass_percentage': 60,
            }
        )
        if created:
            tech_qs = [
                ('What does "WWW" stand for?', [('World Wide Web', True), ('World Wide Wire', False), ('Wide Web World', False), ('Web World Wide', False)], 'The World Wide Web was invented by Tim Berners-Lee in 1989.'),
                ('Which company created the Python programming language?', [('None — Guido van Rossum created it', True), ('Microsoft', False), ('Apple', False), ('Google', False)], 'Python was created by Guido van Rossum and first released in 1991.'),
                ('What does CPU stand for?', [('Central Processing Unit', True), ('Core Power Unit', False), ('Computer Processing Unit', False), ('Central Program Utility', False)], 'The CPU is the primary component that executes instructions in a computer.'),
                ('Which company made the first iPhone?', [('Apple', True), ('Samsung', False), ('Nokia', False), ('Motorola', False)], 'Apple introduced the first iPhone in January 2007 at Macworld.'),
                ('What is the binary representation of the decimal number 5?', [('101', True), ('110', False), ('011', False), ('100', False)], '5 in binary is 101 (4 + 0 + 1).'),
                ('What does "HTML" stand for?', [('HyperText Markup Language', True), ('HighText Machine Language', False), ('Hyperlink and Text Markup Language', False), ('Home Tool Markup Language', False)], 'HTML is the standard markup language for web pages.'),
            ]
            for i, (text, choices, explanation) in enumerate(tech_qs):
                q = Question.objects.create(quiz=quiz3, text=text, order=i+1, explanation=explanation)
                for c_text, is_correct in choices:
                    Choice.objects.create(question=q, text=c_text, is_correct=is_correct)

        # ---- GEOGRAPHY QUIZ ----
        quiz4, created = Quiz.objects.get_or_create(
            title='World Geography',
            defaults={
                'description': 'Capitals, continents, mountains and oceans — how well do you know our planet?',
                'category': categories['Geography'],
                'difficulty': 'medium',
                'time_limit': 300,
                'pass_percentage': 60,
            }
        )
        if created:
            geo_qs = [
                ('What is the capital of Australia?', [('Canberra', True), ('Sydney', False), ('Melbourne', False), ('Brisbane', False)], 'Canberra became Australia\'s capital in 1913, chosen as a compromise between Sydney and Melbourne.'),
                ('Which is the longest river in the world?', [('The Nile', True), ('Amazon', False), ('Yangtze', False), ('Mississippi', False)], 'The Nile River stretches approximately 6,650 km through northeastern Africa.'),
                ('Mount Everest is located in which mountain range?', [('Himalayas', True), ('Andes', False), ('Alps', False), ('Rockies', False)], 'Mount Everest is the highest peak in the Himalayas at 8,848.86m.'),
                ('Which country has the most natural lakes?', [('Canada', True), ('Russia', False), ('USA', False), ('Brazil', False)], 'Canada has over 31,500 lakes larger than 3 km² — more than any other country.'),
                ('What is the smallest country in the world?', [('Vatican City', True), ('Monaco', False), ('San Marino', False), ('Liechtenstein', False)], 'Vatican City covers just 0.44 km² within Rome, Italy.'),
            ]
            for i, (text, choices, explanation) in enumerate(geo_qs):
                q = Question.objects.create(quiz=quiz4, text=text, order=i+1, explanation=explanation)
                for c_text, is_correct in choices:
                    Choice.objects.create(question=q, text=c_text, is_correct=is_correct)

        # ---- SPORTS QUIZ ----
        quiz5, created = Quiz.objects.get_or_create(
            title='Sports Trivia',
            defaults={
                'description': 'From football to tennis, test your sporting knowledge with this fun quiz!',
                'category': categories['Sports'],
                'difficulty': 'easy',
                'time_limit': 240,
                'pass_percentage': 50,
            }
        )
        if created:
            sports_qs = [
                ('How many players are in a standard football (soccer) team?', [('11', True), ('9', False), ('12', False), ('10', False)], 'Each football team plays with 11 players on the field.'),
                ('In which sport is a "shuttlecock" used?', [('Badminton', True), ('Tennis', False), ('Squash', False), ('Table Tennis', False)], 'A shuttlecock (or birdie) is used in badminton.'),
                ('How many rings are on the Olympic flag?', [('5', True), ('4', False), ('6', False), ('7', False)], 'The five Olympic rings represent the five continents united by the Olympic movement.'),
                ('In tennis, what term is used for a score of 40-40?', [('Deuce', True), ('Match point', False), ('Tie-break', False), ('Love-all', False)], 'Deuce occurs when both players reach 40 points; a player must win two consecutive points to win the game.'),
            ]
            for i, (text, choices, explanation) in enumerate(sports_qs):
                q = Question.objects.create(quiz=quiz5, text=text, order=i+1, explanation=explanation)
                for c_text, is_correct in choices:
                    Choice.objects.create(question=q, text=c_text, is_correct=is_correct)

        self.stdout.write(self.style.SUCCESS('✅ Database seeded successfully!'))
        self.stdout.write('   📊 Quizzes created: Science, History, Technology, Geography, Sports')
        self.stdout.write('   👤 Demo user: username=demo, password=demo1234')

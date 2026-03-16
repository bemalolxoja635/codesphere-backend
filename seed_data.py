"""
seed_data.py — codesphere-backend/ papkasiga qo'ying va ishga tushiring:
  python seed_data.py
"""
import os, sys, django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
django.setup()

from users.models import User
from courses.models import Course, Lesson, Quiz

# ── Admin topish yoki yaratish ─────────────────────
admin, _ = User.objects.get_or_create(
    email='saidjamolovab@gmail.com',
    defaults=dict(username='begimoy', role='admin', is_staff=True, is_superuser=True)
)
admin.set_password('18061806')
admin.save()
print('✅ Admin:', admin.email)

# ── Kurslar ────────────────────────────────────────
COURSES = [
    dict(
        title_uz='Python dasturlash',
        title_ru='Программирование на Python',
        title_en='Python Programming',
        desc_uz="Python dasturlash tilini noldan o'rganib, real loyihalar yarating.",
        desc_ru='Изучите Python с нуля и создайте реальные проекты.',
        emoji='🐍', level='beginner', is_free=True, price=0,
        lessons=[
            dict(order=1, week=1, is_free=True, xp=50,
                 title_uz="Python o'rnatish va sozlash",
                 title_ru='Установка Python',
                 content_uz="Python 3.x ni yuklab oling va birinchi dasturingizni yozing.",
                 video_url='https://www.youtube.com/embed/rfscVS0vtbw',
                 code='\n'.join([
                     '# Birinchi Python dastur',
                     'print("Salom, Dunyo!")',
                     '',
                     'ism = "Sardor"',
                     'yosh = 22',
                     'print("Ismim: " + ism + ", yoshim: " + str(yosh))',
                 ]),
                 quiz=[
                     dict(q="Python qaysi yilda yaratilgan?",
                          a='1985', b='1991', c='2000', d='2008', ans='b'),
                     dict(q='print() nima qiladi?',
                          a="Faylga yozadi", b="Ekranga chiqaradi", c="O'chiradi", d="Saqlaydi", ans='b'),
                     dict(q='Python fayl kengaytmasi?',
                          a='.java', b='.js', c='.py', d='.cpp', ans='c'),
                 ]),
            dict(order=2, week=1, is_free=False, xp=60,
                 title_uz="O'zgaruvchilar va ma'lumot turlari",
                 title_ru='Переменные и типы данных',
                 content_uz="str, int, float, bool, list, dict turlarini o'rganing.",
                 video_url='https://www.youtube.com/embed/_uQrJ0TkZlc',
                 code='\n'.join([
                     'ism   = "Dilnoza"',
                     'yosh  = 21',
                     'ball  = 4.75',
                     'fanlar = ["Python", "Django", "SQL"]',
                     '',
                     'print(type(ism))',
                     'print(ism + ": " + str(yosh) + " yosh")',
                     'for fan in fanlar:',
                     '    print("  " + fan)',
                 ]),
                 quiz=[
                     dict(q="int('42') nima?", a="'42'", b='42', c='42.0', d='Xato', ans='b'),
                     dict(q='type(3.14)?', a='int', b='str', c='float', d='bool', ans='c'),
                 ]),
            dict(order=3, week=2, is_free=False, xp=70,
                 title_uz='Shartli operatorlar (if/else)',
                 title_ru='Условные операторы',
                 content_uz='if, elif, else operatorlarini o\'rganing.',
                 video_url='https://www.youtube.com/embed/DZwmZ8Usvnk',
                 code='\n'.join([
                     'yosh = 20',
                     'if yosh >= 18:',
                     '    print("Kattakon!")',
                     'else:',
                     '    print("Voyaga yetmagan")',
                 ]),
                 quiz=[
                     dict(q="elif nechta bo'lishi mumkin?", a='1', b='2', c='Istalgancha', d="Umuman yo'q", ans='c'),
                     dict(q='5 > 3 and 2 < 1?', a='True', b='False', c='None', d='Xato', ans='b'),
                 ]),
        ]
    ),
    dict(
        title_uz='JavaScript va Web',
        title_ru='JavaScript и Web',
        title_en='JavaScript and Web',
        desc_uz="JavaScript orqali zamonaviy web saytlar yarating.",
        desc_ru='Создавайте современные сайты с помощью JavaScript.',
        emoji='⚡', level='beginner', is_free=False, price=49000,
        lessons=[
            dict(order=1, week=1, is_free=True, xp=50,
                 title_uz="JavaScript asoslari",
                 title_ru='Основы JavaScript',
                 content_uz="const, let, var, funksiyalar va massivlar.",
                 video_url='https://www.youtube.com/embed/hdI2bqOjy3c',
                 code='\n'.join([
                     'const ism = "Sardor"',
                     'let yosh = 22',
                     'console.log("Salom, " + ism)',
                     '',
                     'const fanlar = ["JS", "React", "Node"]',
                     'fanlar.forEach(fan => console.log("  " + fan))',
                 ]),
                 quiz=[
                     dict(q="const bilan nima qilib bo'lmaydi?",
                          a="O'qish", b="Qayta tayinlash", c="Xususiyat o'zgartirish", d="Chaqirish", ans='b'),
                     dict(q="typeof null?", a='null', b='undefined', c='object', d='string', ans='c'),
                 ]),
            dict(order=2, week=1, is_free=False, xp=60,
                 title_uz="DOM bilan ishlash",
                 title_ru='Работа с DOM',
                 content_uz="HTML elementlarini JavaScript orqali boshqaring.",
                 video_url='https://www.youtube.com/embed/y17RuWkWdn8',
                 code='\n'.join([
                     '// DOM simulatsiya',
                     'const elements = ["div", "p", "span", "h1"]',
                     'elements.forEach((el, i) => {',
                     '  console.log("Element " + (i+1) + ": <" + el + ">")',
                     '})',
                 ]),
                 quiz=[
                     dict(q="document.getElementById() nima qaytaradi?",
                          a='string', b='HTML element', c='array', d='null', ans='b'),
                 ]),
            dict(order=3, week=2, is_free=False, xp=70,
                 title_uz="Async/Await va Promise",
                 title_ru='Async/Await и Promise',
                 content_uz="Asinxron dasturlashni o'rganing.",
                 video_url='https://www.youtube.com/embed/V_Kr9OSfDeU',
                 code='\n'.join([
                     'async function asosiy() {',
                     '  console.log("Boshlanmoqda...")',
                     '  const natijalar = await Promise.all([',
                     '    Promise.resolve("Python"),',
                     '    Promise.resolve("JavaScript"),',
                     '  ])',
                     '  natijalar.forEach(n => console.log("  " + n))',
                     '  console.log("Tugadi!")',
                     '}',
                     'asosiy()',
                 ]),
                 quiz=[
                     dict(q="async funksiya nima qaytaradi?",
                          a='string', b='Promise', c='undefined', d='null', ans='b'),
                     dict(q="await faqat qayerda ishlatiladi?",
                          a='if ichida', b='for ichida', c='async funksiya ichida', d='istalgan joyda', ans='c'),
                 ]),
        ]
    ),
    dict(
        title_uz='React - Frontend Framework',
        title_ru='React - Frontend Framework',
        title_en='React - Frontend Framework',
        desc_uz="React bilan zamonaviy UI komponentlar yarating.",
        desc_ru='Создавайте современные UI компоненты с React.',
        emoji='⚛️', level='intermediate', is_free=False, price=79000,
        lessons=[
            dict(order=1, week=1, is_free=True, xp=60,
                 title_uz="React komponentlar",
                 title_ru='React компоненты',
                 content_uz="Funksional komponentlar va props.",
                 video_url='https://www.youtube.com/embed/SqcY0GlETPk',
                 code='\n'.join([
                     'function Komponent(props) {',
                     '  return "<div>Salom, " + props.ism + "!</div>"',
                     '}',
                     'console.log(Komponent({ ism: "Sardor" }))',
                 ]),
                 quiz=[
                     dict(q="React da UI nima bilan yoziladi?",
                          a='HTML', b='JSX', c='CSS', d='XML', ans='b'),
                     dict(q="Props nima?",
                          a='Holat', b='Ota-komponentdan ma\'lumot', c='CSS stili', d='Funksiya', ans='b'),
                 ]),
            dict(order=2, week=1, is_free=False, xp=70,
                 title_uz="Hooks va State",
                 title_ru='Hooks и State',
                 content_uz="useState, useEffect hooklarini o'rganing.",
                 video_url='https://www.youtube.com/embed/-MlNBTSCeq8',
                 code='\n'.join([
                     '// useState misoli',
                     'let counter = 0',
                     'const inc = () => ++counter',
                     'const dec = () => --counter',
                     '',
                     'inc(); inc(); inc()',
                     'console.log("3x inc: " + counter)',
                     'dec()',
                     'console.log("1x dec: " + counter)',
                 ]),
                 quiz=[
                     dict(q="useState nima qaytaradi?",
                          a='faqat qiymat', b='faqat setter', c='[qiymat, setter]', d='object', ans='c'),
                     dict(q="useEffect qachon ishlaydi?",
                          a="Hech qachon", b="Faqat bir marta", c="Komponent render bo'lganda", d="Faqat unmount da", ans='c'),
                 ]),
        ]
    ),
    dict(
        title_uz='Django Backend',
        title_ru='Django Backend',
        title_en='Django Backend Development',
        desc_uz="Django bilan kuchli backend API yarating.",
        desc_ru='Создайте мощный backend API с Django.',
        emoji='🟢', level='intermediate', is_free=False, price=99000,
        lessons=[
            dict(order=1, week=1, is_free=True, xp=60,
                 title_uz="Django loyiha tuzilmasi",
                 title_ru='Структура проекта Django',
                 content_uz="Django fayl tuzilmasi va asosiy komponentlar.",
                 video_url='https://www.youtube.com/embed/F5mRW0jo-U4',
                 code='\n'.join([
                     '# Django loyiha tuzilmasi',
                     'INSTALLED_APPS = [',
                     '    "django.contrib.admin",',
                     '    "rest_framework",',
                     '    "users",',
                     '    "courses",',
                     ']',
                     '',
                     'class Course:',
                     '    def __init__(self, title, price):',
                     '        self.title = title',
                     '        self.price = price',
                     '    def show(self):',
                     '        return self.title + " - " + str(self.price)',
                     '',
                     'k = Course("Python", 49000)',
                     'print(k.show())',
                 ]),
                 quiz=[
                     dict(q="Django qaysi tilda yozilgan?",
                          a='JavaScript', b='Python', c='Ruby', d='Java', ans='b'),
                     dict(q="models.py nima uchun?",
                          a="URL routing", b="HTML shablonlar", c="Ma'lumotlar bazasi modellari", d="Testlar", ans='c'),
                 ]),
            dict(order=2, week=1, is_free=False, xp=70,
                 title_uz="Modellar va Migratsiyalar",
                 title_ru='Модели и Миграции',
                 content_uz="Django ORM va migratsiyalar.",
                 video_url='https://www.youtube.com/embed/GWkEVxB58QI',
                 code='\n'.join([
                     '# ORM simulatsiya',
                     'class QuerySet:',
                     '    def __init__(self, data): self.data = data',
                     '    def filter(self, **kw):',
                     '        return QuerySet([d for d in self.data',
                     '                         if all(str(v).lower() in str(d.get(k,"")).lower()',
                     '                                for k,v in kw.items())])',
                     '    def count(self): return len(self.data)',
                     '    def __iter__(self): return iter(self.data)',
                     '',
                     'DB = QuerySet([',
                     '    {"title": "Python", "level": "beginner"},',
                     '    {"title": "Django", "level": "intermediate"},',
                     '])',
                     'for item in DB.filter(level="beginner"):',
                     '    print(item["title"])',
                 ]),
                 quiz=[
                     dict(q="makemigrations nima qiladi?",
                          a="Migratsiyani qo'llaydi", b="Migratsiya fayli yaratadi", c="Bazani o'chiradi", d="Server ishga tushiradi", ans='b'),
                     dict(q="migrate nima qiladi?",
                          a="Migratsiya fayli yaratadi", b="Migratsiyani bazaga qo'llaydi", c="Modelni o'chiradi", d="Admin yaratadi", ans='b'),
                 ]),
        ]
    ),
    dict(
        title_uz="SQL va Ma'lumotlar Bazasi",
        title_ru='SQL и Базы данных',
        title_en='SQL and Databases',
        desc_uz="SQL orqali ma'lumotlar bazasini boshqarishni o'rganing.",
        desc_ru='Научитесь управлять базами данных с помощью SQL.',
        emoji='🗄️', level='beginner', is_free=False, price=59000,
        lessons=[
            dict(order=1, week=1, is_free=True, xp=50,
                 title_uz="SQL asoslari: SELECT",
                 title_ru='Основы SQL: SELECT',
                 content_uz="SELECT, WHERE, ORDER BY buyruqlarini o'rganing.",
                 video_url='https://www.youtube.com/embed/HXV3zeQKqGY',
                 code='\n'.join([
                     'import sqlite3',
                     'conn = sqlite3.connect(":memory:")',
                     'cur = conn.cursor()',
                     'cur.execute("""CREATE TABLE students (',
                     '    id INTEGER PRIMARY KEY, name TEXT, score INTEGER',
                     ')""")',
                     'cur.executemany("INSERT INTO students VALUES (?,?,?)", [',
                     '    (1, "Ali", 95), (2, "Vali", 78), (3, "Guli", 88)',
                     '])',
                     'conn.commit()',
                     '',
                     'for row in cur.execute("SELECT name, score FROM students ORDER BY score DESC"):',
                     '    print(row[0] + ": " + str(row[1]))',
                     'conn.close()',
                 ]),
                 quiz=[
                     dict(q="SELECT * FROM nima?",
                          a="Jadval yaratish", b="Barcha ustunlarni tanlash", c="O'chirish", d="Qo'shish", ans='b'),
                     dict(q="WHERE nima uchun?",
                          a="Saralash", b="Filtrlash", c="Guruhlash", d="Qo'shish", ans='b'),
                 ]),
            dict(order=2, week=1, is_free=False, xp=70,
                 title_uz="JOIN va munosabatlar",
                 title_ru='JOIN и отношения',
                 content_uz="INNER JOIN, LEFT JOIN buyruqlarini o'rganing.",
                 video_url='https://www.youtube.com/embed/Yh4CrPHVBdE',
                 code='\n'.join([
                     'import sqlite3',
                     'conn = sqlite3.connect(":memory:")',
                     'cur = conn.cursor()',
                     'cur.executescript("""',
                     'CREATE TABLE users (id INT, name TEXT);',
                     'CREATE TABLE courses (id INT, title TEXT);',
                     'CREATE TABLE enrollments (user_id INT, course_id INT);',
                     'INSERT INTO users VALUES (1,"Ali"),(2,"Vali");',
                     'INSERT INTO courses VALUES (1,"Python"),(2,"SQL");',
                     'INSERT INTO enrollments VALUES (1,1),(1,2),(2,1);',
                     '""")',
                     '',
                     'sql = "SELECT u.name, c.title FROM users u JOIN enrollments e ON u.id=e.user_id JOIN courses c ON e.course_id=c.id"',
                     'for row in cur.execute(sql):',
                     '    print(row[0] + " -> " + row[1])',
                     'conn.close()',
                 ]),
                 quiz=[
                     dict(q="INNER JOIN nima?",
                          a="Faqat chap jadval", b="Ikkala jadvalda mavjud yozuvlar", c="Barcha yozuvlar", d="Hech nima", ans='b'),
                     dict(q="LEFT JOIN nima?",
                          a="Faqat o'ng jadval", b="Faqat mos yozuvlar", c="Chap jadval + mos yozuvlar", d="Ikkala jadval hammasi", ans='c'),
                 ]),
        ]
    ),
]

# ── Ma'lumotlarni bazaga yozish ────────────────────
print('\n📦 Kurslar va darslar yaratilmoqda...\n')
for cdata in COURSES:
    lessons_data = cdata.pop('lessons')
    course, created = Course.objects.get_or_create(
        title_uz=cdata['title_uz'],
        defaults={**cdata, 'instructor': admin, 'is_approved': True, 'is_active': True}
    )
    if not created:
        for k, v in cdata.items():
            setattr(course, k, v)
        course.save()
    action = 'Yaratildi' if created else 'Yangilandi'
    print(f'  {"✅" if created else "🔄"} {action}: {course.title_uz}')

    for ldata in lessons_data:
        quiz_data = ldata.pop('quiz', [])
        code = ldata.pop('code', '')
        week = ldata.pop('week', 1)
        lesson, lcreated = Lesson.objects.get_or_create(
            course=course,
            order=ldata['order'],
            defaults={
                'title_uz':         ldata.get('title_uz', ''),
                'title_ru':         ldata.get('title_ru', ''),
                'content_uz':       ldata.get('content_uz', ''),
                'video_url':        ldata.get('video_url', ''),
                'code_sample':      code,
                'is_free':          ldata.get('is_free', False),
                'xp_reward':        ldata.get('xp', 50),
                'week_number':      week,
                'duration_minutes': 10,
            }
        )
        if not lcreated:
            lesson.title_uz    = ldata.get('title_uz', lesson.title_uz)
            lesson.title_ru    = ldata.get('title_ru', lesson.title_ru)
            lesson.content_uz  = ldata.get('content_uz', lesson.content_uz)
            lesson.video_url   = ldata.get('video_url', lesson.video_url)
            lesson.code_sample = code
            lesson.is_free     = ldata.get('is_free', lesson.is_free)
            lesson.xp_reward   = ldata.get('xp', lesson.xp_reward)
            lesson.week_number = week
            lesson.save()

        # Quizlar
        if quiz_data:
            Quiz.objects.filter(lesson=lesson).delete()
            for qd in quiz_data:
                Quiz.objects.create(
                    lesson=lesson,
                    question=qd['q'],
                    option_a=qd['a'],
                    option_b=qd['b'],
                    option_c=qd['c'],
                    option_d=qd['d'],
                    answer=qd['ans'],
                )
        la = '✅' if lcreated else '  '
        print(f'    {la} Dars {ldata["order"]}: {ldata.get("title_uz","")} ({len(quiz_data)} quiz)')

print('\n🎉 Hammasi tayyor!')
print(f'   Kurslar: {Course.objects.count()}')
print(f'   Darslar: {Lesson.objects.count()}')
print(f'   Quizlar: {Quiz.objects.count()}')
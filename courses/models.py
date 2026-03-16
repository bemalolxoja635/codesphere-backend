from django.db import models   
class Course(models.Model):
    LEVEL_CHOICES = [
        ('beginner',     'Boshliqan'),
        ('intermediate', "O'\''rta"),
        ('advanced',     'Pro'),
    ]
    LANG_CHOICES = [
        ('uz', "O'\''zbek"),
        ('ru', 'Russian'),
        ('en', 'English'),
    ]
    title_uz    = models.CharField(max_length=200)
    title_ru    = models.CharField(max_length=200, blank=True)
    title_en    = models.CharField(max_length=200, blank=True)
    desc_uz     = models.TextField()
    desc_ru     = models.TextField(blank=True)
    desc_en     = models.TextField(blank=True)
    instructor  = models.ForeignKey('users.User', on_delete=models.CASCADE, related_name='courses')
    emoji       = models.CharField(max_length=10, default='book')
    level       = models.CharField(max_length=20, choices=LEVEL_CHOICES, default='beginner')
    language    = models.CharField(max_length=5, choices=LANG_CHOICES, default='uz')
    price       = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    is_free     = models.BooleanField(default=False)
    is_active   = models.BooleanField(default=True)
    is_approved = models.BooleanField(default=False)
    thumbnail   = models.ImageField(upload_to='courses/', blank=True, null=True)
    created_at  = models.DateTimeField(auto_now_add=True)
    updated_at  = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title_uz

    @property
    def total_lessons(self):
        return self.lessons.count()

    @property
    def total_students(self):
        from users.models import CourseEnrollment
        return CourseEnrollment.objects.filter(course_id=self.id).count()

    @property
    def avg_rating(self):
        ratings = list(self.reviews.all())
        if not ratings:
            return 0
        return round(sum(r.rating for r in ratings) / len(ratings), 1)


class Lesson(models.Model):
    course           = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='lessons')
    title_uz         = models.CharField(max_length=200)
    title_ru         = models.CharField(max_length=200, blank=True)
    title_en         = models.CharField(max_length=200, blank=True)
    content_uz       = models.TextField(blank=True)
    content_ru       = models.TextField(blank=True)
    content_en       = models.TextField(blank=True)
    video_url        = models.URLField(blank=True)
    code_sample      = models.TextField(blank=True)
    order            = models.PositiveIntegerField(default=0)
    week_number      = models.PositiveIntegerField(default=1)
    xp_reward        = models.PositiveIntegerField(default=50)
    duration_minutes = models.PositiveIntegerField(default=10)
    is_free          = models.BooleanField(default=False)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title_uz


class Quiz(models.Model):
    lesson   = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name='quizzes')
    question = models.TextField()
    option_a = models.CharField(max_length=200)
    option_b = models.CharField(max_length=200)
    option_c = models.CharField(max_length=200)
    option_d = models.CharField(max_length=200)
    answer   = models.CharField(max_length=1, choices=[('a','A'),('b','B'),('c','C'),('d','D')])

    def __str__(self):
        return self.question[:50]


class Review(models.Model):
    course     = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='reviews')
    user       = models.ForeignKey('users.User', on_delete=models.CASCADE)
    rating     = models.PositiveSmallIntegerField(choices=[(i,i) for i in range(1,6)])
    comment    = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('course', 'user')

    def __str__(self):
        return f'{self.user} - {self.course.title_uz}'

from django.db import models

class Introduction(models.Model):
    name = models.CharField(max_length=100)
    address = models.TextField()
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    bio = models.TextField(blank=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = "Introductions"  # For admin display

class Qualification(models.Model):
    education = models.CharField(max_length=200)  # e.g., "BSc in Computer Science"
    institution = models.CharField(max_length=200)
    year = models.IntegerField()  # Graduation year
    description = models.TextField(blank=True)
    github_link = models.URLField(blank=True, verbose_name="GitHub Link")

    def __str__(self):
        return f"{self.education} - {self.institution}"

class Project(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    github_link = models.URLField(verbose_name="GitHub Link")
    technologies = models.CharField(max_length=200)  # e.g., "Django, React"
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
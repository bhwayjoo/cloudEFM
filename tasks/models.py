from django.db import models


class Task(models.Model):
    """
    Simple Task model for the To-Do List application.
    """
    title = models.CharField(max_length=200, verbose_name='Task Title')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Created At')
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Task'
        verbose_name_plural = 'Tasks'
    
    def __str__(self):
        return self.title

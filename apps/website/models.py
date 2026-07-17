from django.db import models
from django.urls import reverse
from django_editorjs_fields import EditorJsJSONField
import re

class News(models.Model):
    title = models.CharField(max_length=200, verbose_name="Заголовок")
    slug = models.SlugField(max_length=200, unique=True, verbose_name="URL")
    
    # НОВОЕ ПОЛЕ: Миниатюра для карточки новости
    thumbnail = models.ImageField(
        upload_to="news_thumbnails/", 
        blank=True, 
        null=True, 
        verbose_name="Миниатюра (Превью)"
    )
    
    text = EditorJsJSONField(verbose_name="Содержимое новости") 
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата")
    is_published = models.BooleanField(default=True, verbose_name="Опубликовано")

    class Meta:
        verbose_name = "Новость"
        verbose_name_plural = "Новости"

    def __str__(self):
        return self.title
    @property
    def preview(self):
        if not self.text:
            return ""

        result = []

        for block in self.text.get("blocks", []):
            text = block.get("data", {}).get("text")
            if text:
                # Убираем HTML-теги
                clean = re.sub(r"<[^>]*>", "", text)
                result.append(clean)

        return " ".join(result)[:80] + "..."

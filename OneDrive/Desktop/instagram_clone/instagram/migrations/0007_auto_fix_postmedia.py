# Manual migration to fix PostMedia model
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('instagram', '0006_alter_post_image_postmedia'),
    ]

    operations = [
        migrations.RemoveField(
            model_name='postmedia',
            name='file',
        ),
        migrations.RemoveField(
            model_name='postmedia',
            name='media_type',
        ),
        migrations.RemoveField(
            model_name='postmedia',
            name='created',
        ),
        migrations.AddField(
            model_name='postmedia',
            name='image',
            field=models.ImageField(blank=True, null=True, upload_to='posts/'),
        ),
        migrations.AddField(
            model_name='postmedia',
            name='video',
            field=models.FileField(blank=True, null=True, upload_to='videos/'),
        ),
        migrations.AlterField(
            model_name='postmedia',
            name='order',
            field=models.IntegerField(default=0),
        ),
        migrations.AlterModelOptions(
            name='postmedia',
            options={'ordering': ['order']},
        ),
    ]

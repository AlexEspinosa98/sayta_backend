from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


def marcar_hipotesis(apps, schema_editor):
    TerminoLeng = apps.get_model('terminos', 'TerminoLeng')
    TerminoLeng.objects.filter(tipo_morfema='hipótesis').update(verificado=False, origen='patron')


class Migration(migrations.Migration):
    dependencies = [
        ('terminos', '0001_initial'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]
    operations = [
        migrations.AddField(model_name='terminoleng', name='origen', field=models.CharField(choices=[('comunidad', 'Comunidad / hablante'), ('taller', 'Taller de lengua'), ('documento', 'Documento o glosario fuente'), ('ia', 'Sugerido por IA'), ('estadistico', 'Deducido de frases (estadística)'), ('patron', 'Construido por patrón')], db_index=True, default='comunidad', max_length=20)),
        migrations.AddField(model_name='terminoleng', name='verificado', field=models.BooleanField(db_index=True, default=True)),
        migrations.AddField(model_name='terminoleng', name='nota_origen', field=models.TextField(blank=True, default='')),
        migrations.AddField(model_name='terminoleng', name='verificado_por', field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='terminos_verificados', to=settings.AUTH_USER_MODEL)),
        migrations.AddField(model_name='terminoleng', name='verificado_en', field=models.DateTimeField(blank=True, null=True)),
        migrations.RunPython(marcar_hipotesis, migrations.RunPython.noop),
    ]

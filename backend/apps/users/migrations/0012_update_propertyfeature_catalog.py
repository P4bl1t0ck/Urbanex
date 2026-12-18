from django.db import migrations
import re
import unicodedata


def _normalize_slug(value):
    collapsed = ' '.join((value or '').strip().split())
    decomposed = unicodedata.normalize('NFKD', collapsed)
    ascii_text = ''.join(ch for ch in decomposed if not unicodedata.combining(ch)).lower()
    return re.sub(r'[^a-z0-9]+', '-', ascii_text).strip('-')


UPDATED_BASE_FEATURES = [
    # Quick picks y taxonomía actualizada
    ('Parqueadero visitas', 'services', ['departamento', 'casa', 'local', 'terreno'], True, 50),
    (
        'Parqueadero para personas con discapacidad',
        'accessibility',
        ['departamento', 'casa', 'local', 'terreno'],
        True,
        140,
    ),
    ('Área de lavandería', 'amenities', ['departamento', 'casa'], True, 200),
    ('Generador eléctrico', 'services', ['departamento', 'casa', 'local', 'terreno'], True, 300),
    ('Fibra óptica', 'services', ['departamento', 'casa', 'local', 'terreno'], True, 320),
    ('Medidor independiente', 'services', ['casa', 'departamento', 'local', 'terreno'], True, 330),
    # Nuevos atributos clave solicitados
    ('Salón comunal', 'amenities', ['departamento', 'casa'], False, 230),
    ('Área infantil', 'amenities', ['departamento', 'casa'], False, 235),
    ('Lobby/recepción', 'security', ['departamento', 'local'], False, 265),
    ('Parqueadero cubierto', 'services', ['casa', 'departamento', 'local'], False, 332),
    ('Parqueadero descubierto', 'services', ['casa', 'departamento', 'local', 'terreno'], False, 334),
    ('Walk-in closet', 'amenities', ['casa', 'departamento'], False, 242),
    ('Sala de estar/TV', 'amenities', ['casa', 'departamento'], False, 244),
    ('Aire acondicionado', 'amenities', ['casa', 'departamento', 'local'], False, 246),
    ('Calefón/calefacción', 'services', ['casa', 'departamento', 'local'], False, 336),
    ('Cocina americana', 'amenities', ['casa', 'departamento'], False, 248),
    ('Amoblado', 'amenities', ['casa', 'departamento', 'local'], False, 252),
    ('Vista panorámica', 'outdoor', ['casa', 'departamento', 'terreno'], False, 295),
    ('Remodelado', 'amenities', ['casa', 'departamento', 'local'], False, 254),
]


def update_base_catalog(apps, schema_editor):
    PropertyFeature = apps.get_model('users', 'PropertyFeature')
    db_alias = schema_editor.connection.alias

    # Renombrar claves heredadas de 0011 si existen
    renames = [
        ('sala-comunal', 'Salón comunal', 'salon-comunal'),
        (
            'parqueadero-para-discapacidad',
            'Parqueadero para personas con discapacidad',
            'parqueadero-para-personas-con-discapacidad',
        ),
    ]
    for old_slug, new_name, new_slug in renames:
        old_obj = PropertyFeature.objects.using(db_alias).filter(slug=old_slug).first()
        if old_obj and not PropertyFeature.objects.using(db_alias).filter(slug=new_slug).exists():
            old_obj.name = new_name
            old_obj.slug = new_slug
            old_obj.save()

    for name, category, applicable_types, is_quick_pick, sort_order in UPDATED_BASE_FEATURES:
        slug = _normalize_slug(name)
        PropertyFeature.objects.using(db_alias).update_or_create(
            slug=slug,
            defaults={
                'name': name,
                'category': category,
                'applicable_types': applicable_types,
                'is_base': True,
                'is_quick_pick': is_quick_pick,
                'sort_order': sort_order,
            },
        )


class Migration(migrations.Migration):

    dependencies = [
        ('users', '0011_propertyfeature_and_property_features'),
    ]

    operations = [
        migrations.RunPython(update_base_catalog, migrations.RunPython.noop),
    ]

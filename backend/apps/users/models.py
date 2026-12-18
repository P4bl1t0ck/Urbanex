from django.core.exceptions import ValidationError
from django.db import models
from django.contrib.auth.models import AbstractUser, UserManager as DjangoUserManager
from django.conf import settings 
import re
import unicodedata
import uuid
from datetime import timedelta

from django.utils import timezone


def activation_token_expiry():
    return timezone.now() + timedelta(hours=24)


class UserManager(DjangoUserManager):
    def create_superuser(self, username, email=None, password=None, **extra_fields):
        extra_fields.setdefault("role", User.Role.ADMIN)
        return super().create_superuser(
            username,
            email=email,
            password=password,
            **extra_fields,
        )


# Create your models here.
class User(AbstractUser):
    class Role(models.TextChoices):
        ADMIN = "admin", "Administrador"
        ADVISOR = "asesor", "Asesor"

    email = models.EmailField(unique=True)
    role = models.CharField(max_length=20, choices=Role.choices, default=Role.ADVISOR)
    failed_attempts = models.PositiveIntegerField(default=0)
    is_locked = models.BooleanField(default=False)
    phone = models.CharField(max_length=32, blank=True, default="")
    deactivation_reason = models.TextField(blank=True, default="")
    password_changed_at = models.DateTimeField(default=timezone.now)

    objects = UserManager()

    def set_password(self, raw_password):
        super().set_password(raw_password)
        self.password_changed_at = timezone.now()

    def save(self, *args, **kwargs):
        update_fields = kwargs.get("update_fields")
        if update_fields is not None and "password" in update_fields:
            self.password_changed_at = timezone.now()
            kwargs["update_fields"] = set(update_fields) | {"password_changed_at"}
        super().save(*args, **kwargs)


class UserActivationToken(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="activation_tokens",
    )
    token_hash = models.CharField(max_length=64, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField(default=activation_token_expiry)
    used_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"Activation token for user {self.user_id}"


class PasswordResetToken(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="password_reset_tokens",
    )
    token_hash = models.CharField(max_length=64, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()
    is_used = models.BooleanField(default=False)

    def __str__(self):
        return f"Password reset token for user {self.user_id}"


def normalize_feature_key(value):
    collapsed = " ".join((value or "").strip().split())
    decomposed = unicodedata.normalize("NFKD", collapsed)
    ascii_text = "".join(ch for ch in decomposed if not unicodedata.combining(ch)).lower()
    return re.sub(r"[^a-z0-9]+", "-", ascii_text).strip("-")


class PropertyFeature(models.Model):
    CATEGORY_CHOICES = [
        ("amenities", "Comodidades y extras"),
        ("security", "Seguridad y accesos"),
        ("outdoor", "Exteriores"),
        ("services", "Servicios e infraestructura"),
        ("accessibility", "Accesibilidad"),
        ("custom", "Personalizadas"),
    ]

    name = models.CharField(max_length=80)
    slug = models.SlugField(max_length=100, unique=True)
    category = models.CharField(max_length=32, choices=CATEGORY_CHOICES, default="custom")
    applicable_types = models.JSONField(default=list, blank=True)
    is_base = models.BooleanField(default=False)
    is_quick_pick = models.BooleanField(default=False)
    sort_order = models.PositiveIntegerField(default=100)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["sort_order", "name"]

    def is_applicable_to(self, property_type):
        return not self.applicable_types or property_type in self.applicable_types

    def clean(self):
        self.name = " ".join((self.name or "").strip().split())
        self.slug = normalize_feature_key(self.name)
        if len(self.name) < 3 or not self.slug:
            raise ValidationError({"name": "El atributo debe tener al menos 3 caracteres."})
        if not any(ch.isalpha() for ch in self.name):
            raise ValidationError({"name": "El atributo debe incluir letras, no solo números o símbolos."})
        valid_types = {choice[0] for choice in Property.PROPERTY_TYPES}
        if not isinstance(self.applicable_types, list) or any(
            item not in valid_types for item in self.applicable_types
        ):
            raise ValidationError({"applicable_types": "Tipos de inmueble inválidos."})

    def save(self, *args, **kwargs):
        self.full_clean()
        return super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Property(models.Model):
    #The class about every property.
    # We create 
    OPERATION_CHOICES = [('venta','Venta'),('arriendo','Arriendo'),]
    PROPERTY_TYPES = [('casa','Casa'),('departamento','Departamento'),('local','Local Comercial'),('terreno','Terreno'),]
    STATUS_CHOICES = [('captacion','En captación'),('disponible','Disponible'),('reservador','Reservado'),('vendido', 'Vendido'),('arrendado', 'Arrendado'),('no_disponible', 'No disponible'),]
    
    title = models.CharField(max_length=200)
    description = models.TextField()
    property_type = models.CharField(max_length=20, choices=PROPERTY_TYPES, default='departamento')
    # Venta es el valor de compatibilidad de los registros existentes, confirmado
    # por Sebas (2026-11-17). La API exige elegir operación en cada alta nueva.
    operation_type = models.CharField(max_length=10, choices=OPERATION_CHOICES, default='venta')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='captacion') # We add the status field to our model, for better handle errors
    
    price = models.DecimalField(max_digits=12, decimal_places=2)
    area_m2 = models.FloatField()
    bedrooms = models.PositiveIntegerField(default=0)
    bathrooms = models.PositiveIntegerField(default=0)
    parking_spaces = models.PositiveIntegerField(default=0)
    location = models.CharField(max_length=500)
    # HU-05: Coordenadas exactas capturadas con el mapa (6 decimales ~ 10 cm)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)

    #HU-01 Y HU-02 : Asesor captador y responsable inicial
    agent = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name='properties'  # <-- Se corrigió 'realted_name'
    )
    
    # HU-09: Motivo  de salida del mercado si pasa a No Disponible
    unavailability_reason = models.TextField(blank=True, null=True)
    features = models.ManyToManyField(PropertyFeature, blank=True, related_name="properties")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.CheckConstraint(condition=models.Q(operation_type__in=['venta', 'arriendo']),
                                   name='property_operation_valid'),
            models.CheckConstraint(condition=~models.Q(property_type='terreno') | models.Q(bedrooms=0, bathrooms=0),
                                   name='land_without_rooms'),
        ]

    def save(self, *args, **kwargs):
        if self.property_type == 'terreno':
            self.bedrooms = self.bathrooms = 0
            if kwargs.get('update_fields') is not None:
                kwargs['update_fields'] = set(kwargs['update_fields']) | {'bedrooms', 'bathrooms'}
        return super().save(*args, **kwargs)
    
    def __str__(self):
        # Definimos nuestra respuesta en string con un simple estatus y titulo.
        return f"{self.title} ({self.status})"
    
class PropertyImage(models.Model): #We create the model for the images of our properties
    '''
    Modelo para guardar multiples imagnees por cada propiedad por medio de una FK a Property
    '''
    property = models.ForeignKey( #La conexion directa de Property(model) con las imagenes como FK.
        Property,
        on_delete=models.CASCADE,
        related_name='images'
    )
    
    image = models.ImageField(upload_to='properties/images/')#Folder de guardado de imagenes
    caption = models.CharField(max_length=150, blank=True, null=True) # Descripcion
    uploaded_at = models.DateTimeField(auto_now_add=True) #Info de carga.
    
    def __str__(self):
        return f"Imagen de {self.property.title}" 
    #Nuestro ToString de nuestra clase

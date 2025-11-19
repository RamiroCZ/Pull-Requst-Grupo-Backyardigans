from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed
from wtforms import StringField, TextAreaField, IntegerField, SelectField, DateField, FloatField, SubmitField
from wtforms.validators import DataRequired, Email, NumberRange, Length

class ReviewForm(FlaskForm):
    user_name = StringField('Nombre', validators=[DataRequired(), Length(max=50)])
    user_email = StringField('Correo', validators=[DataRequired(), Email()])
    comment = TextAreaField('Comentario', validators=[DataRequired(), Length(max=500)])
    rating = SelectField('Calificación', choices=[(5,'5 Estrellas'),(4,'4'),(3,'3'),(2,'2'),(1,'1')], validators=[DataRequired()])
    submit = SubmitField('Enviar Reseña')

class BookingForm(FlaskForm):
    parent_name = StringField('Nombre del padre/madre', validators=[DataRequired()])
    phone = StringField('Teléfono', validators=[DataRequired()])
    date = DateField('Fecha del evento', format='%Y-%m-%d', validators=[DataRequired()])
    time = StringField('Hora (ej: 3:00 PM)', validators=[DataRequired()])
    guests = IntegerField('Número de niños', validators=[DataRequired(), NumberRange(min=5, max=100)])
    message = TextAreaField('Mensaje (opcional)')
    submit = SubmitField('Reservar')

class AdminLoginForm(FlaskForm):
    username = StringField('Usuario', validators=[DataRequired()])
    password = StringField('Contraseña', validators=[DataRequired()])
    submit = SubmitField('Ingresar')

class SalonRequestForm(FlaskForm):
    name = StringField('Nombre del salón', validators=[DataRequired(), Length(max=100)])
    description = TextAreaField('Descripción', validators=[DataRequired(), Length(max=500)])
    address = StringField('Dirección completa', validators=[DataRequired()])
    phone = StringField('Teléfono')
    whatsapp = StringField('WhatsApp (con +591)')
    email = StringField('Correo', validators=[Email()])
    capacity = IntegerField('Capacidad (niños)', validators=[DataRequired(), NumberRange(min=10, max=200)])
    price_hour = FloatField('Precio por hora (Bs)', validators=[DataRequired(), NumberRange(min=50)])
    lat = FloatField('Latitud (opcional)')
    lng = FloatField('Longitud (opcional)')
    owner_name = StringField('Tu nombre', validators=[DataRequired()])
    owner_email = StringField('Tu correo', validators=[DataRequired(), Email()])
    owner_phone = StringField('Tu teléfono', validators=[DataRequired()])
    photo = FileField('Foto principal', validators=[FileAllowed(['jpg', 'jpeg', 'png', 'webp'])])
    submit = SubmitField('Enviar para revisión')

class SalonEditForm(FlaskForm):
    name = StringField('Nombre del salón', validators=[DataRequired(), Length(max=100)])
    description = TextAreaField('Descripción', validators=[DataRequired(), Length(max=500)])
    address = StringField('Dirección completa', validators=[DataRequired()])
    phone = StringField('Teléfono')
    whatsapp = StringField('WhatsApp (con +591)')
    email = StringField('Correo', validators=[Email()])
    capacity = IntegerField('Capacidad (niños)', validators=[DataRequired(), NumberRange(min=10, max=200)])
    price_hour = FloatField('Precio por hora (Bs)', validators=[DataRequired(), NumberRange(min=50)])
    lat = FloatField('Latitud (opcional)')
    lng = FloatField('Longitud (opcional)')
    photo = FileField('Nueva foto principal', validators=[FileAllowed(['jpg', 'jpeg', 'png', 'webp'])])
    submit = SubmitField('Guardar cambios')
import os
from flask import Flask, render_template, request, redirect, url_for, flash, session, abort
from werkzeug.utils import secure_filename
from config import Config
from models import db, Salon, Photo, Review, Booking, SalonRequest
from forms import ReviewForm, BookingForm, AdminLoginForm, SalonRequestForm, SalonEditForm
from datetime import datetime
import requests
from PIL import Image
from io import BytesIO

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs('instance', exist_ok=True)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

def descargar_foto_ejemplo(url, filename):
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            img = Image.open(BytesIO(response.content))
            img = img.resize((800, 600), Image.Resampling.LANCZOS)
            img.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
            return True
    except:
        pass
    return False

MALAS_PALABRAS = ['mala', 'grosera', 'ofensiva', 'idiota', 'estupido', 'pendejo', 'tonto']

with app.app_context():
    db.create_all()

    if Salon.query.count() == 0:
        salones_data = [
            {"name": "Fiesta Mágica", "description": "Salón con castillo inflable, animación y decoración temática.", "address": "Av. Ballivián #123, Calacoto, La Paz", "phone": "77712345", "whatsapp": "59177712345", "email": "fiestamagica@gmail.com", "capacity": 50, "price_hour": 80.0, "lat": -16.498, "lng": -68.135},
            {"name": "Dulce Sueño", "description": "Temática de princesas y superhéroes. Incluye pintacaritas.", "address": "Calle 21 de Calacoto, La Paz", "phone": "77754321", "whatsapp": "59177754321", "email": "dulcesueno@outlook.com", "capacity": 40, "price_hour": 70.0, "lat": -16.54, "lng": -68.08},
            {"name": "Super Héroes Party", "description": "Fiesta temática de Marvel y DC. Show en vivo.", "address": "Av. Montenegro, San Miguel", "phone": "77798765", "whatsapp": "59177798765", "email": "superheroes@gmail.com", "capacity": 60, "price_hour": 90.0, "lat": -16.535, "lng": -68.085},
            {"name": "Mundo Encantado", "description": "Unicornios, globos y magia. Ideal para niñas.", "address": "Calle 8 de Obrajes, La Paz", "phone": "77745678", "whatsapp": "59177745678", "email": "mundoencantado@hotmail.com", "capacity": 45, "price_hour": 75.0, "lat": -16.525, "lng": -68.1},
            {"name": "Peque Aventura", "description": "Juegos al aire libre y mini granja.", "address": "Zona Sur, Achumani", "phone": "77711223", "whatsapp": "59177711223", "email": "pequeaventura@gmail.com", "capacity": 70, "price_hour": 85.0, "lat": -16.55, "lng": -68.07},
            {"name": "Castillo de Colores", "description": "Castillo inflable gigante y piscina de pelotas.", "address": "Av. Bush, Miraflores", "phone": "77733445", "whatsapp": "59177733445", "email": "castillocolores@bolivia.com", "capacity": 55, "price_hour": 78.0, "lat": -16.49, "lng": -68.12},
            {"name": "Mini Planet", "description": "Temática espacial con astronautas y cohetes.", "address": "Calle 15 de Calacoto", "phone": "77766778", "whatsapp": "59177766778", "email": "miniplanet@gmail.com", "capacity": 35, "price_hour": 95.0, "lat": -16.538, "lng": -68.082},
            {"name": "Jardín de Sonrisas", "description": "Área verde, juegos y merienda saludable.", "address": "Irpavi, La Paz", "phone": "77788990", "whatsapp": "59177788990", "email": "jardinsonrisas@live.com", "capacity": 50, "price_hour": 72.0, "lat": -16.545, "lng": -68.075},
            {"name": "Payasito Loco", "description": "Payasos, magia y globoflexia en vivo.", "address": "Sopocachi, Plaza Avaroa", "phone": "77722334", "whatsapp": "59177722334", "email": "payasitoloco@gmail.com", "capacity": 40, "price_hour": 68.0, "lat": -16.505, "lng": -68.13},
            {"name": "Arcoíris Kids", "description": "Fiesta multicolor con música y baile.", "address": "Cota Cota, La Paz", "phone": "77755667", "whatsapp": "59177755667", "email": "arcoiriskids@bolivia.bo", "capacity": 65, "price_hour": 88.0, "lat": -16.53, "lng": -68.09}
        ]
        for data in salones_data:
            salon = Salon(**data)
            db.session.add(salon)
        db.session.commit()

    if Photo.query.count() == 0:
        urls = [
            "https://images.unsplash.com/photo-1517486808906-6ca8b3f04846?w=800",
            "https://images.unsplash.com/photo-1571019613454-1cb2f99b2d8b?w=800",
            "https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=800",
            "https://images.unsplash.com/photo-1516589178581-6cd7833ae3b2?w=800",
            "https://images.unsplash.com/photo-1560806887-1e4cd0b6cbd6?w=800",
            "https://images.unsplash.com/photo-1581291518857-4e27b48ff24d?w=800",
            "https://images.unsplash.com/photo-1600585154340-be6161a56a0c?w=800",
            "https://images.unsplash.com/photo-1527526029430-1cbc9275177b?w=800",
            "https://images.unsplash.com/photo-1519225421980-715cb0215aed?w=800",
            "https://images.unsplash.com/photo-1517457373958-b7bdd4587205?w=800"
        ]
        salones = Salon.query.all()
        for i, salon in enumerate(salones):
            if i < len(urls):
                filename = f"ejemplo_{i+1}.jpg"
                if descargar_foto_ejemplo(urls[i], filename):
                    photo = Photo(filename=filename, salon_id=salon.id)
                    db.session.add(photo)
        db.session.commit()

@app.route('/')
def index():
    query = request.args.get('q', '').strip()
    salones = Salon.query
    if query:
        salones = salones.filter(Salon.name.ilike(f'%{query}%') | Salon.address.ilike(f'%{query}%'))
    salones = salones.all()
    return render_template('index.html', salones=salones, query=query)

@app.route('/salon/<int:salon_id>', methods=['GET', 'POST'])
def salon_detail(salon_id):
    salon = Salon.query.get_or_404(salon_id)
    review_form = ReviewForm()
    booking_form = BookingForm()

    if review_form.validate_on_submit():
        comment = review_form.comment.data.lower()
        if any(palabra in comment for palabra in MALAS_PALABRAS):
            flash('El comentario contiene palabras inapropiadas.', 'danger')
        else:
            review = Review(
                user_name=review_form.user_name.data,
                user_email=review_form.user_email.data,
                comment=review_form.comment.data,
                rating=int(review_form.rating.data),
                salon_id=salon_id
            )
            db.session.add(review)
            db.session.commit()
            flash('Reseña enviada. Esperando aprobación.', 'success')
        return redirect(url_for('salon_detail', salon_id=salon_id))

    if booking_form.validate_on_submit():
        booking = Booking(
            parent_name=booking_form.parent_name.data,
            phone=booking_form.phone.data,
            date=booking_form.date.data.strftime('%Y-%m-%d'),
            time=booking_form.time.data,
            guests=booking_form.guests.data,
            message=booking_form.message.data or '',
            salon_id=salon_id
        )
        db.session.add(booking)
        db.session.commit()
        flash(f'¡Reserva enviada a {salon.name}!', 'success')
        return redirect(url_for('salon_detail', salon_id=salon_id))

    reviews = [r for r in salon.reviews if r.approved]
    return render_template('salon.html', salon=salon, review_form=review_form, booking_form=booking_form, reviews=reviews)

@app.route('/agregar-salon', methods=['GET', 'POST'])
def agregar_salon():
    form = SalonRequestForm()
    if form.validate_on_submit():
        filename = None
        if form.photo.data:
            file = form.photo.data
            filename = secure_filename(f"request_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{file.filename}")
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
        req = SalonRequest(
            name=form.name.data,
            description=form.description.data,
            address=form.address.data,
            phone=form.phone.data,
            whatsapp=form.whatsapp.data,
            email=form.email.data,
            capacity=form.capacity.data,
            price_hour=form.price_hour.data,
            lat=form.lat.data,
            lng=form.lng.data,
            owner_name=form.owner_name.data,
            owner_email=form.owner_email.data,
            owner_phone=form.owner_phone.data,
            photo_filename=filename
        )
        db.session.add(req)
        db.session.commit()
        flash('¡Solicitud enviada! El admin la revisará.', 'success')
        return redirect(url_for('index'))
    return render_template('agregar_salon.html', form=form)

@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if session.get('admin'): return redirect(url_for('admin_panel'))
    form = AdminLoginForm()
    if form.validate_on_submit():
        if form.username.data == app.config['ADMIN_USERNAME'] and form.password.data == app.config['ADMIN_PASSWORD']:
            session['admin'] = True
            return redirect(url_for('admin_panel'))
        flash('Credenciales incorrectas', 'danger')
    return render_template('admin_login.html', form=form)

@app.route('/admin')
def admin_panel():
    if not session.get('admin'): return redirect(url_for('admin_login'))
    pending = Review.query.filter_by(approved=False).all()
    bookings = Booking.query.order_by(Booking.created_at.desc()).limit(10).all()
    requests = SalonRequest.query.filter_by(approved=False).all()
    salones = Salon.query.all()
    return render_template('admin.html', pending=pending, bookings=bookings, requests=requests, salones=salones)

@app.route('/approve/<int:review_id>')
def approve(review_id):
    if not session.get('admin'): abort(403)
    r = Review.query.get_or_404(review_id)
    r.approved = True
    r.salon.update_rating()
    db.session.commit()
    flash('Reseña aprobada', 'success')
    return redirect(url_for('admin_panel'))

@app.route('/admin/delete-review/<int:review_id>')
def delete_review(review_id):
    if not session.get('admin'): abort(403)
    r = Review.query.get_or_404(review_id)
    db.session.delete(r)
    db.session.commit()
    flash('Reseña eliminada', 'danger')
    return redirect(url_for('admin_panel'))

@app.route('/admin/aprobar-salon/<int:request_id>')
def aprobar_salon(request_id):
    if not session.get('admin'): abort(403)
    req = SalonRequest.query.get_or_404(request_id)
    if not req.approved:
        salon = Salon(
            name=req.name, description=req.description, address=req.address,
            phone=req.phone, whatsapp=req.whatsapp, email=req.email,
            capacity=req.capacity, price_hour=req.price_hour, lat=req.lat, lng=req.lng
        )
        db.session.add(salon)
        db.session.flush()
        if req.photo_filename:
            db.session.add(Photo(filename=req.photo_filename, salon_id=salon.id))
        req.approved = True
        db.session.commit()
        flash(f'Salón "{salon.name}" publicado.', 'success')
    return redirect(url_for('admin_panel'))

@app.route('/admin/rechazar-salon/<int:request_id>')
def rechazar_salon(request_id):
    if not session.get('admin'): abort(403)
    req = SalonRequest.query.get_or_404(request_id)
    db.session.delete(req)
    db.session.commit()
    flash('Solicitud rechazada.', 'danger')
    return redirect(url_for('admin_panel'))

@app.route('/admin/edit-salon/<int:salon_id>', methods=['GET', 'POST'])
def edit_salon(salon_id):
    if not session.get('admin'): abort(403)
    salon = Salon.query.get_or_404(salon_id)
    form = SalonEditForm(obj=salon)
    if form.validate_on_submit():
        form.populate_obj(salon)
        if form.photo.data:
            file = form.photo.data
            filename = secure_filename(f"edit_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{file.filename}")
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
            db.session.add(Photo(filename=filename, salon_id=salon.id))
        db.session.commit()
        flash('Salón actualizado.', 'success')
        return redirect(url_for('admin_panel'))
    return render_template('edit_salon.html', form=form, salon=salon)

@app.route('/logout')
def logout():
    session.pop('admin', None)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
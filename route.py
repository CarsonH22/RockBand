# routes.py
from flask import Flask, render_template
from models import Band

app = Flask(__name__)

@app.route('/bands/<int:band_id>')
def show_band(band_id):
    band = Band.query.get_or_404(band_id)
    return render_template('band_detail.html', band=band)

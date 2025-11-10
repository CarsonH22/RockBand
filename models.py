from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

band_album = db.Table('band_album',
    db.Column('band_id', db.Integer, db.ForeignKey('bands.id'), primary_key=True),
    db.Column('album_id', db.Integer, db.ForeignKey('albums.id'), primary_key=True)
)

class Band(db.Model):
    ...

class Album(db.Model):
    ...

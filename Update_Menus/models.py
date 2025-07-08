from db import db

class SiteSettings(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    domain = db.Column(db.String(100))
    company_name = db.Column(db.String(100))
        # Relationship: site settings has many banners
    banners = db.relationship('Banner', backref='site', lazy=True, cascade="all, delete")

class Banner(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text, nullable=True)
    image = db.Column(db.String(200), nullable=False)

    site_id = db.Column(db.Integer, db.ForeignKey('site_settings.id'), nullable=False)
    sweeper = db.Column(db.String(200))
    footer = db.Column(db.String(200))

class MainMenu(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    submenus = db.relationship('SubMenu', backref='main_menu', cascade="all, delete", lazy=True)

class SubMenu(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    main_menu_id = db.Column(db.Integer, db.ForeignKey('main_menu.id'), nullable=False)

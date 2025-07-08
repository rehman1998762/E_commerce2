import os
from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from werkzeug.utils import secure_filename
from Update_Menus.models import db, SiteSettings, MainMenu, SubMenu, Banner

update_bp = Blueprint('update_menus', __name__, template_folder='templates', static_folder='static', static_url_path='/')


@update_bp.route('/update-menus', methods=['GET', 'POST'])
def update_menus():
    settings = SiteSettings.query.first()
    main_menus = MainMenu.query.all()

    if request.method == 'POST':
        try:
            # ----------- SiteSettings Fields -------------
            domain = request.form.get('domain', '')
            company_name = request.form.get('company_name', '')

            # ----------- Create or Update SiteSettings -------------
            if not settings:
                settings = SiteSettings()
                db.session.add(settings)
                db.session.commit()  # To get settings.id for foreign key

            settings.domain = domain
            settings.company_name = company_name
            db.session.commit()

            # ----------- Remove Old Banners for this SiteSettings -------------
            Banner.query.filter_by(site_id=settings.id).delete()
            db.session.commit()

            # ----------- Handle New Banners -------------
            banner_titles = request.form.getlist('banner_title[]')
            banner_descriptions = request.form.getlist('banner_description[]')
            banner_files = request.files.getlist('banner_image[]')
            sweepers = request.form.getlist('banner_sweeper[]')
            footers = request.form.getlist('banner_footer[]')

            for i in range(len(banner_files)):
                file = banner_files[i]
                title = banner_titles[i] if i < len(banner_titles) else ''
                description = banner_descriptions[i] if i < len(banner_descriptions) else ''
                sweeper = sweepers[i] if i < len(sweepers) else ''
                footer = footers[i] if i < len(footers) else ''

                if file and file.filename:
                    filename = secure_filename(file.filename)
                    file_path = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
                    file.save(file_path)

                    banner = Banner(
                        title=title,
                        description=description,
                        image=filename,
                        sweeper=sweeper,
                        footer=footer,
                        site_id=settings.id
                    )
                    db.session.add(banner)

            db.session.commit()

            # ----------- Remove Old Menus -------------
            SubMenu.query.delete()
            MainMenu.query.delete()
            db.session.commit()

            # ----------- Add New Main Menus and Submenus -------------
            main_menus = request.form.getlist('main_menu[]')
            for i, main_name in enumerate(main_menus):
                if main_name.strip():
                    main_menu = MainMenu(name=main_name)
                    db.session.add(main_menu)
                    db.session.commit()

                    sub_menus = request.form.getlist(f'sub_menu_{i}[]')
                    for sub_name in sub_menus:
                        if sub_name.strip():
                            sub_menu = SubMenu(name=sub_name, main_menu_id=main_menu.id)
                            db.session.add(sub_menu)

            db.session.commit()
            flash('Settings, banners, and menus updated successfully!', 'success')
            return redirect(url_for('update_menus.update_menus'))

        except Exception as e:
            db.session.rollback()
            flash(f'Error updating settings: {str(e)}', 'error')

    return render_template('update.html', settings=settings, main_menus=main_menus,enumerate=enumerate)

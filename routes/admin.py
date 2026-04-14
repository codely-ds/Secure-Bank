from flask import Blueprint, render_template, Response, flash, redirect, url_for
from models.user import User
from models.transaction import Transaction
from models import db
from utils.decorators import admin_required
import csv
from io import StringIO

admin_bp = Blueprint('admin_bp', __name__)

@admin_bp.route('/admin')
@admin_required
def admin_panel():
    users = User.query.filter_by(is_admin=False).all()
    return render_template('admin.html', users=users)

@admin_bp.route('/admin/delete/<int:user_id>')
@admin_required
def delete_user(user_id):
    user = User.query.get(user_id)
    if user and not user.is_admin:
        Transaction.query.filter_by(user_id=user.id).delete()
        db.session.delete(user)
        db.session.commit()
        flash('User deleted successfully.', 'success')
    return redirect(url_for('admin_bp.admin_panel'))

@admin_bp.route('/admin/export')
@admin_required
def export_csv():
    output = StringIO()
    writer = csv.writer(output)
    
    # Header
    writer.writerow(['ID', 'Username', 'Balance', 'Created At'])
    
    users = User.query.filter_by(is_admin=False).all()
    for u in users:
        writer.writerow([u.id, u.username, u.balance, 'N/A'])
    
    output.seek(0)
    return Response(
        output,
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment;filename=users.csv"}
    )
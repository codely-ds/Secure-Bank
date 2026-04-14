from flask import Blueprint, render_template, request, redirect, url_for, session, flash, jsonify
from models import db
from models.user import User
from models.transaction import Transaction
from utils.decorators import login_required
from sqlalchemy import func

banking_bp = Blueprint('banking_bp', __name__)

@banking_bp.route('/dashboard', methods=['GET', 'POST'])
@login_required
def dashboard():
    user = User.query.get(session['user_id'])
    
    if request.method == 'POST':
        action = request.form.get('action')
        amount = float(request.form.get('amount', 0))
        
        if action == 'deposit':
            if amount > 0:
                user.balance += amount
                trans = Transaction(user_id=user.id, amount=amount, trans_type='deposit')
                db.session.add(trans)
                db.session.commit()
                flash(f'Deposited ${amount:.2f}', 'success')
            else:
                flash('Invalid amount', 'danger')
                
        elif action == 'withdraw':
            if amount > 0 and user.balance >= amount:
                user.balance -= amount
                trans = Transaction(user_id=user.id, amount=amount, trans_type='withdraw')
                db.session.add(trans)
                db.session.commit()
                flash(f'Withdrew ${amount:.2f}', 'success')
            else:
                flash('Insufficient funds or invalid amount', 'danger')
        
        return redirect(url_for('banking_bp.dashboard'))
    
    # Get last 5 transactions for quick view
    recent_trans = Transaction.query.filter_by(user_id=user.id)\
        .order_by(Transaction.timestamp.desc()).limit(5).all()
        
    return render_template('dashboard.html', user=user, transactions=recent_trans)

@banking_bp.route('/history')
@login_required
def history():
    page = request.args.get('page', 1, type=int)
    user_id = session['user_id']
    transactions = Transaction.query.filter_by(user_id=user_id)\
        .order_by(Transaction.timestamp.desc())\
        .paginate(page=page, per_page=10)
    return render_template('history.html', transactions=transactions)

@banking_bp.route('/api/balance')
@login_required
def api_balance():
    user = User.query.get(session['user_id'])
    labels = []
    data = []
    
    # Simple chart logic: Get last 7 transactions to show balance trend
    # Note: This is a simplified calculation for the chart
    trans = Transaction.query.filter_by(user_id=user.id)\
        .order_by(Transaction.timestamp.asc()).all()
    
    running_balance = 0
    for t in trans:
        if t.trans_type == 'deposit':
            running_balance += t.amount
        else:
            running_balance -= t.amount
        labels.append(t.timestamp.strftime('%m/%d'))
        data.append(running_balance)
        
    return jsonify({
        'balance': user.balance,
        'chart_data': {
            'labels': labels[-7:],  # Last 7
            'data': data[-7:]
        }
    })
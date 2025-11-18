from django.shortcuts import render, redirect
from .models import Community, Book, BorrowRecord, GemReward
from django.contrib.auth.decorators import login_required
from django.utils import timezone

@login_required
def community_books(request, community_id):
    community = Community.objects.get(id=community_id)
    books = Book.objects.filter(community=community)
    return render(request, 'books.html', {'community': community, 'books': books})

@login_required
def borrow_book(request, book_id):
    book = Book.objects.get(id=book_id)
    record = BorrowRecord.objects.create(user=request.user, book=book)
    # Auto-gem logic: Only after return, increase gem
    return redirect('community_books', community_id=book.community.id)

@login_required
def return_book(request, record_id):
    record = BorrowRecord.objects.get(id=record_id)
    record.returned_on = timezone.now()
    record.save()
    GemReward.objects.create(user=record.user, gems=1, reason="Returned on time")
    return redirect('community_books', community_id=record.book.community.id)
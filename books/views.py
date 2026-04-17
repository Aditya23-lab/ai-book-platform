# from rest_framework.decorators import api_view
# from rest_framework.response import Response
# from .models import Book
# from .serializers import BookSerializer
# from .scraper import scrape_books
# from .ai import generate_summary
# from .ai import generate_recommendation
# from .ai import generate_genre


# # GET all books
# @api_view(['GET'])
# def get_books(request):
#     books = Book.objects.all()
#     serializer = BookSerializer(books, many=True)
#     return Response(serializer.data)

# # GET single book
# @api_view(['GET'])
# def get_book(request, id):
#     try:
#         book = Book.objects.get(id=id)
#     except Book.DoesNotExist:
#         return Response({"error": "Book not found"}, status=404)
#     book.views_count += 1
#     book.save()

#     serializer = BookSerializer(book)
#     return Response(serializer.data)

# @api_view(['GET', 'POST'])
# def upload_books(request):
#     from .embedding import store_books_embeddings   # moved here

#     scrape_books()

#     books = Book.objects.all()
#     store_books_embeddings(books)

#     return Response({"message": "Books scraped + embeddings stored"})
# @api_view(['GET'])
# def get_summary(request, id):
#     try:
#         book = Book.objects.get(id=id)
#     except Book.DoesNotExist:
#         return Response({"error": "Book not found"}, status=404)

#     summary = generate_summary(book.description or "No description available")

#     return Response({
#         "title": book.title,
#         "summary": summary
#     })
    
# @api_view(['GET'])
# def get_recommendation(request, id):
#     try:
#         book = Book.objects.get(id=id)
#     except Book.DoesNotExist:
#         return Response({"error": "Book not found"}, status=404)

#     recommendation = generate_recommendation(book.description or "No description available")

#     return Response({
#         "title": book.title,
#         "recommendation": recommendation
#     })   
    
# @api_view(['POST'])
# def ask_question(request):
#     from .embedding import query_books
#     import requests

#     question = request.data.get("question")

#     if not question:
#         return Response({"error": "Question is required"}, status=400)

#     # 🔹 Step 1: Get similar books
#     results = query_books(question)

#     documents = results.get("documents", [[]])[0]
#     metadatas = results.get("metadatas", [[]])[0]
#     print("DOCUMENTS:", documents)
#     print("METADATA:", metadatas)

#     # 🔹 Step 2: Build context
#     context = ""
#     for i, doc in enumerate(documents):
#         title = metadatas[i].get("title", "Unknown") if i < len(metadatas) else "Unknown"
#         context += f"\nBook Title: {title}\nDescription: {doc}\n"

#     # 🔹 Step 3: Call LM Studio (INSIDE FUNCTION ✅)
#     response = requests.post(
#         "http://127.0.0.1:1234/v1/chat/completions",
#         json={
#             "model": "mistral-7b-instruct-v0.2",
#             "messages": [
#                 {
#                     "role": "user",
#                     "content": f"""
# You are a STRICT book assistant.

# RULES (DO NOT BREAK):
# - Use ONLY the provided context
# - DO NOT use outside knowledge
# - DO NOT guess anything
# - ONLY mention books from the context
# - If answer is not clearly in context, reply EXACTLY:
#   Not enough information

# Context:
# {context}

# Question:
# {question}

# Answer:
# """
#                 }
#             ],
#             "temperature": 0,
#             "max_tokens": 150
#         }
#     )

#     # 🔹 Step 4: Extract answer
#     try:
#         answer = response.json()["choices"][0]["message"]["content"].strip()
#     except:
#         answer = "Error generating response"

#     # 🔹 Step 5: Sources
#     print("DEBUG: deduplication running")
#     sources = []
#     if metadatas:
#        meta = metadatas[0]   # 🔥 only best match
#        sources.append({
#           "title": meta.get("title", "Unknown"),
#           "url": meta.get("url", "N/A")
#         })

#     return Response({
#         "answer": answer,
#         "sources": sources
#     })
    
# @api_view(['GET'])
# def get_genre(request, id):
#     try:
#         book = Book.objects.get(id=id)
#     except Book.DoesNotExist:
#         return Response({"error": "Book not found"}, status=404)

#     genre = generate_genre(book.description or "No description")

#     return Response({
#         "title": book.title,
#         "genre": genre
#     })    


from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Book
from .serializers import BookSerializer
from .scraper import scrape_books
from .ai import generate_summary, generate_recommendation, generate_genre


# GET all books
@api_view(['GET'])
def get_books(request):
    books = Book.objects.all()
    serializer = BookSerializer(books, many=True)
    return Response(serializer.data)


# GET single book
@api_view(['GET'])
def get_book(request, id):
    try:
        book = Book.objects.get(id=id)
    except Book.DoesNotExist:
        return Response({"error": "Book not found"}, status=404)

    book.views_count += 1
    book.save()

    serializer = BookSerializer(book)
    return Response(serializer.data)


# SCRAPE + EMBEDDINGS
@api_view(['GET', 'POST'])
def upload_books(request):
    from .embedding import store_books_embeddings

    scrape_books()

    books = Book.objects.all()
    store_books_embeddings(books)

    return Response({"message": "Books scraped + embeddings stored"})


# SUMMARY
@api_view(['GET'])
def get_summary(request, id):
    try:
        book = Book.objects.get(id=id)
    except Book.DoesNotExist:
        return Response({"error": "Book not found"}, status=404)

    summary = generate_summary(book.description or "No description available")

    return Response({
        "title": book.title,
        "summary": summary
    })


# RECOMMENDATION
@api_view(['GET'])
def get_recommendation(request, id):
    try:
        book = Book.objects.get(id=id)
    except Book.DoesNotExist:
        return Response({"error": "Book not found"}, status=404)

    recommendation = generate_recommendation(book.description or "No description available")

    return Response({
        "title": book.title,
        "recommendation": recommendation
    })


# GENRE
@api_view(['GET'])
def get_genre(request, id):
    try:
        book = Book.objects.get(id=id)
    except Book.DoesNotExist:
        return Response({"error": "Book not found"}, status=404)

    genre = generate_genre(book.description or "No description")

    return Response({
        "title": book.title,
        "genre": genre
    })


# 🔥 ASK AI (FINAL FIXED VERSION)
@api_view(['POST'])
def ask_question(request):
    from .embedding import query_books
    import requests

    question = request.data.get("question")

    if not question:
        return Response({"error": "Question is required"}, status=400)

    # 🔹 Step 1: Get similar books
    results = query_books(question)

    documents = results.get("documents", [[]])[0]
    metadatas = results.get("metadatas", [[]])[0]

    print("DOCUMENTS:", documents)
    print("METADATA:", metadatas)

    # 🔥 FIX 1: Handle empty context
    if not documents:
        return Response({
            "answer": "No relevant data found",
            "sources": []
        })

    # 🔹 Step 2: Build context
    context = ""
    for i, doc in enumerate(documents):
        title = metadatas[i].get("title", "Unknown") if i < len(metadatas) else "Unknown"
        context += f"\nBook Title: {title}\nDescription: {doc}\n"

    try:
        # 🔥 FIX 2: Stable LM Studio call + timeout
        response = requests.post(
            "http://127.0.0.1:1234/v1/chat/completions",
            json={
                "model": "mistral-7b-instruct-v0.2",
                "messages": [
                    {
                        "role": "user",
                        "content": f"""
Answer the question using ONLY the context.

Context:
{context}

Question:
{question}

If not found, say: Not enough information
"""
                    }
                ],
                "temperature": 0,
                "max_tokens": 100
            },
            timeout=20   # 🔥 IMPORTANT
        )

        answer = response.json()["choices"][0]["message"]["content"].strip()

    except Exception as e:
        print("ERROR:", str(e))
        answer = "Error generating response"

    # 🔹 Step 3: Sources
    sources = []
    if metadatas:
        meta = metadatas[0]
        sources.append({
            "title": meta.get("title", "Unknown"),
            "url": meta.get("url", "N/A")
        })

    return Response({
        "answer": answer,
        "sources": sources
    })
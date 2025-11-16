import threading
from flask import Flask, jsonify, request, send_file
import webbrowser
import random

app = Flask(__name__)

# Function to open the web browser
def open_browser():
    webbrowser.open('http://127.0.0.1:5000')

# Start a new thread to open the web browser
threading.Thread(target=open_browser).start()

# Define book titles and authors for each genre
book_data = {
    "fiction": {
        "titles": ["The Great Gatsby", "To Kill a Mockingbird", "Pride and Prejudice", "1984", "The Catcher in the Rye"],
        "authors": ["F. Scott Fitzgerald", "Harper Lee", "Jane Austen", "George Orwell", "J.D. Salinger"]
    },
    "horror": {
        "titles": ["The Shining", "Dracula", "It", "Frankenstein", "The Haunting of Hill House"],
        "authors": ["Stephen King", "Bram Stoker", "Stephen King", "Mary Shelley", "Shirley Jackson"]
    },
    "comedy": {
        "titles": ["Good Omens", "Bridget Jones's Diary", "The Hitchhiker's Guide to the Galaxy", "Bossypants", "The Importance of Being Earnest"],
        "authors": ["Neil Gaiman, Terry Pratchett", "Helen Fielding", "Douglas Adams", "Tina Fey", "Oscar Wilde"]
    },    
    "historical": {
        "titles": ["Ponniyin Selvan", "Sivagamiyin Sapatham", "Parthiban Kanavu", "Silapathikaram", "Manimekalai"],
        "authors": ["Kalki Krishnamurthy", "Kalki Krishnamurthy", "Kalki Krishnamurthy", "Ilango Adigal", "Seethalai Saathanaar"]
    },
    "fantasy": {
        "titles": ["The Hobbit", "Harry Potter", "The Name of the Wind", "Mistborn: The Final Empire", "A Game of Thrones"],
        "authors": ["J.R.R. Tolkien", "J.K. Rowling", "Patrick Rothfuss", "Brandon Sanderson", "George R.R. Martin"]
    },
    "romance": {
        "titles": ["Pride and Prejudice", "Jane Eyre", "Wuthering Heights", "The Notebook", "Romeo and Juliet"],
        "authors": ["Jane Austen", "Charlotte Brontë", "Emily Brontë", "Nicholas Sparks", "William Shakespeare"]
    },
    "mystery": {
        "titles": ["The Maltese Falcon", "And Then There Were None", "The Girl with the Dragon Tattoo", "Gone Girl", "The Da Vinci Code"],
        "authors": ["Dashiell Hammett", "Agatha Christie", "The Girl with the Dragon Tattoo", "Gillian Flynn", "Dan Brown"]
    },
    "memoir": {
        "titles": ["The Diary of a Young Girl", "Angela's Ashes", "Educated", "Becoming", "Night"],
        "authors": ["Anne Frank", "Frank McCour", "Tara Westover", "Michelle Obama", "Elie Wiesel"]
    },
    "short story": {
        "titles": ["Siddharpa Puttichali", "Stories of Kanniyakumari", "The Son Disappeared as Maniyan", "Golden Little Stories", "Unreachable Dreams"],
        "authors": ["Sujatha", "Bharathidasan", "Sujatha", "ayakanthan", "Sujatha"]
    },
    "biography": {
        "titles": ["Steve Jobs", "The Diary of a Young Girl", "Long Walk to Freedom", "The Autobiography of Malcolm X", "Unbroken: A World War II Story of Survival, Resilience, and Redemption"],
        "authors": ["Walter Isaacson", "Anne Frank", "Nelson Mandela", "Malcolm X", "Laura Hillenbrand"]
    },
    "spirituality": {
        "titles": ["The Power of Now", "The Alchemist", "Siddhartha", "A New Earth: Awakening to Your Life's Purpose", "The Celestine Prophecy"],
        "authors": ["Eckhart Tolle", "Paulo Coelho", "Hermann Hesse", "Eckhart Tolle", "James Redfield"]
    }
}

# Function to generate random book data for a given genre
def generate_books(genre):
    genre_data = book_data.get(genre.lower())
    if genre_data:
        titles = genre_data['titles']
        authors = genre_data['authors']
        
        books = []
        for i in range(len(titles)):
            book = {
                "title": titles[i],
                "author": authors[i],
                "pages": random.randint(100, 500),
                "year": random.randint(1800, 2022),
                "link": f"https://en.wikipedia.org/wiki/{titles[i].lower().replace(' ', '_')}",
                "genre": genre.capitalize()
            }
            books.append(book)
        return books
    else:
        return None

# Route for getting book recommendations based on genre
@app.route('/recommend_book', methods=['POST'])
def recommend_book():
    req_data = request.get_json()
    genre = req_data.get('genre', '').strip().lower()  # Ensure genre is lowercased and stripped of leading/trailing spaces
    if genre:
        books = generate_books(genre)
        if books:
            return jsonify({'response': books})
        else:
            return jsonify({'response': 'No books found for the specified genre.'}), 404
    else:
        return jsonify({'response': 'Please provide a valid genre.'}), 400

# Route for greeting message
@app.route('/greet')
def greet():
    return "Welcome to the Book Recommendation System! Please provide a genre to get book."

# Route for serving the HTML interface
@app.route('/')
def index():
    return send_file('index.html')

if __name__ == '__main__':
    app.run(debug=True)

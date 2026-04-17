import { useParams } from "react-router-dom";
import { useEffect, useState } from "react";
import axios from "axios";

function BookDetail() {
  const { id } = useParams();

  const [book, setBook] = useState(null);
  const [summary, setSummary] = useState("");
  const [recommendation, setRecommendation] = useState("");
  const [genre, setGenre] = useState("");
  const [question, setQuestion] = useState("");
  const [chatHistory, setChatHistory] = useState([]);
  const [loading, setLoading] = useState(false);

  // 🔹 Fetch book
  useEffect(() => {
    axios
      .get(`http://127.0.0.1:8000/api/books/${id}/`)
      .then((res) => setBook(res.data))
      .catch((err) => console.log(err));
  }, [id]);

  // 🔹 Summary
  const fetchSummary = async () => {
    try {
      const res = await axios.get(
        `http://127.0.0.1:8000/api/books/summary/${id}/`
      );
      setSummary(res.data.summary);
    } catch {
      setSummary("Error fetching summary");
    }
  };

  // 🔹 Recommendation
  const fetchRecommendation = async () => {
    try {
      const res = await axios.get(
        `http://127.0.0.1:8000/api/books/recommend/${id}/`
      );
      setRecommendation(res.data.recommendation);
    } catch {
      setRecommendation("Error fetching recommendation");
    }
  };

  // 🔹 Genre
  const fetchGenre = async () => {
    try {
      const res = await axios.get(
        `http://127.0.0.1:8000/api/books/genre/${id}/`
      );
      setGenre(res.data.genre);
    } catch {
      setGenre("Error fetching genre");
    }
  };

  // 🔹 Ask AI (CHAT HISTORY VERSION)
  const askAI = async () => {
    if (!question.trim()) return;

    setLoading(true);

    try {
      const res = await axios.post(
        "http://127.0.0.1:8000/api/books/ask/",
        { question }
      );

      const newEntry = {
        question: question,
        answer: res.data.answer,
      };

      setChatHistory((prev) => [...prev, newEntry]);
      setQuestion("");
    } catch {
      const newEntry = {
        question: question,
        answer: "Error getting answer",
      };

      setChatHistory((prev) => [...prev, newEntry]);
    }

    setLoading(false);
  };

  if (!book) return <div className="text-white p-8">Loading...</div>;

  return (
    <div className="min-h-screen bg-slate-900 text-white p-8">

      {/* TITLE */}
      <h1 className="text-3xl font-bold">{book.title}</h1>
      <p className="text-gray-400 mt-2">👁 {book.views_count} views</p>

      {/* DESCRIPTION */}
      <p className="mt-4 text-gray-300 leading-relaxed">
        {book.description}
      </p>

      {/* BUTTONS */}
      <div className="flex flex-wrap gap-3 mt-6">
        <button
          onClick={fetchSummary}
          className="bg-blue-500 px-4 py-2 rounded hover:bg-blue-600 transition"
        >
          Summary
        </button>

        <button
          onClick={fetchRecommendation}
          className="bg-orange-500 px-4 py-2 rounded hover:bg-orange-600 transition"
        >
          Recommend
        </button>

        <button
          onClick={fetchGenre}
          className="bg-purple-500 px-4 py-2 rounded hover:bg-purple-600 transition"
        >
          Genre
        </button>
      </div>

      {/* SUMMARY */}
      {summary && (
        <div className="mt-6 bg-slate-800 p-4 rounded-lg shadow">
          <h3 className="text-xl font-semibold">📘 Summary</h3>
          <p className="text-gray-300 mt-2">{summary}</p>
        </div>
      )}

      {/* RECOMMENDATION */}
      {recommendation && (
        <div className="mt-6 bg-slate-800 p-4 rounded-lg shadow">
          <h3 className="text-xl font-semibold">📚 Recommendation</h3>
          <p className="text-gray-300 mt-2">{recommendation}</p>
        </div>
      )}

      {/* GENRE */}
      {genre && (
        <div className="mt-6 bg-slate-800 p-4 rounded-lg shadow">
          <h3 className="text-xl font-semibold">🎭 Genre</h3>
          <p className="text-gray-300 mt-2">{genre}</p>
        </div>
      )}

      {/* ASK AI */}
      <div className="mt-8">
        <h3 className="text-xl font-semibold">🤖 Ask AI</h3>

        <div className="flex gap-2 mt-3">
          <input
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            className="flex-1 p-2 rounded text-black"
            placeholder="Ask about this book..."
          />

          <button
            onClick={askAI}
            className="bg-green-500 px-4 rounded hover:bg-green-600"
          >
            Ask
          </button>
        </div>

        {loading && <p className="mt-2">Thinking...</p>}

        {/* CHAT HISTORY */}
        <div className="mt-4 space-y-4">
          {chatHistory.map((chat, index) => (
            <div key={index} className="bg-slate-800 p-3 rounded-lg">
              <p className="text-blue-400 font-semibold">
                Q: {chat.question}
              </p>
              <p className="text-gray-300 mt-1">
                A: {chat.answer}
              </p>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}

export default BookDetail;
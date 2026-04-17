// import { useEffect, useState } from "react";
// import axios from "axios";
// import { useNavigate } from "react-router-dom";

// function App() {
//   const [books, setBooks] = useState([]);
//   const navigate = useNavigate();

//   useEffect(() => {
//     fetchBooks();
//   }, []);

//   const fetchBooks = async () => {
//     try {
//       const res = await axios.get("http://127.0.0.1:8000/api/books/");
//       setBooks(res.data);
//     } catch (err) {
//       console.error("Error fetching books:", err);
//     }
//   };

//   return (
//     <div
//       style={{
//         fontFamily: "sans-serif",
//         background: "#0f172a",
//         minHeight: "100vh",
//         color: "white",
//         padding: "30px",
//       }}
//     >
//        <h1 className="text-3xl text-red-500">Tailwind Working</h1> 
//       {/* HEADER */}
//       <h1 style={{ textAlign: "center", marginBottom: "30px" }}>
//         📚 AI Book Intelligence Platform
//       </h1>

//       {/* BOOK GRID */}
//       <h2 style={{ textAlign: "center" }}>Explore Books</h2>

//       <div
//         style={{
//           display: "grid",
//           gridTemplateColumns: "repeat(auto-fill, minmax(260px, 1fr))",
//           gap: "20px",
//           marginTop: "20px",
//         }}
//       >
//         {books.map((book) => (
//           <div
//             key={book.id}
//             style={{
//               background: "#1e293b",
//               padding: "15px",
//               borderRadius: "12px",
//               transition: "0.3s",
//             }}
//           >
//             <h3 style={{ fontSize: "16px" }}>{book.title}</h3>

//             <p style={{ fontSize: "13px", color: "#cbd5f5" }}>
//               {book.description
//                 ? book.description.split(" ").slice(0, 20).join(" ") + "..."
//                 : "No description available"}
//             </p>

//             {/* views */}
//             <p style={{ fontSize: "12px", color: "#94a3b8" }}>
//               👁 {book.views_count} views
//             </p>

//             {/* NAVIGATION BUTTON */}
//             <div style={{ marginTop: "10px" }}>
//               <button
//                 onClick={() => navigate(`/book/${book.id}`)}
//                 style={{
//                   background: "#22c55e",
//                   border: "none",
//                   padding: "8px",
//                   borderRadius: "6px",
//                   color: "white",
//                   cursor: "pointer",
//                   width: "100%",
//                 }}
//               >
//                 Open
//               </button>
//             </div>
//           </div>
//         ))}
//       </div>
//     </div>
//   );
// }

// export default App;


import { useEffect, useState } from "react";
import axios from "axios";
import { useNavigate } from "react-router-dom";

function App() {
  const [books, setBooks] = useState([]);
  const navigate = useNavigate();

  useEffect(() => {
    fetchBooks();
  }, []);

  const fetchBooks = async () => {
    try {
      const res = await axios.get("http://127.0.0.1:8000/api/books/");
      setBooks(res.data);
    } catch (err) {
      console.error("Error fetching books:", err);
    }
  };

  return (
    <div className="min-h-screen bg-slate-900 text-white p-8 font-sans">

      {/* HEADER */}
      <h1 className="text-3xl font-bold text-center mb-8">
        📚 AI Book Intelligence Platform
      </h1>

      {/* BOOK GRID */}
      <h2 className="text-center text-lg mb-4">Explore Books</h2>

      <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-6 mt-4">
        {books.map((book) => (
          <div
            key={book.id}
            className="bg-slate-800 p-5 rounded-xl shadow-lg hover:scale-105 transition duration-300"
          >
            <h3 className="text-lg font-semibold">{book.title}</h3>

            <p className="text-sm text-gray-300 mt-2">
              {book.description
                ? book.description.split(" ").slice(0, 20).join(" ") + "..."
                : "No description available"}
            </p>

            {/* views */}
            <p className="text-xs text-gray-400 mt-2">
              👁 {book.views_count} views
            </p>

            {/* NAVIGATION BUTTON */}
            <div className="mt-3">
              <button
                onClick={() => navigate(`/book/${book.id}`)}
                className="w-full bg-green-500 hover:bg-green-600 py-2 rounded-lg transition duration-200"
              >
                Open
              </button>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}

export default App;
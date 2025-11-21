import axios from "axios";
import { useEffect } from "react";

function Home() {
  useEffect(() => {
    const token = localStorage.getItem("token");

    axios.get("http://127.0.0.1:8000/profile", {
      headers: {
        Authorization: `Bearer ${token}`,
      },
    })
    .then(res => console.log(res.data))
    .catch(err => console.log(err));
  }, []);

  return (
    <div className="flex flex-col justify-center items-center h-screen bg-green-100">
      <h1 className="text-3xl font-bold text-gray-800 mb-3">Welcome Home!</h1>
      <p>You are successfully logged in 🎉</p>
    </div>
  );
}

export default Home;

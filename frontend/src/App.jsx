import { useState } from 'react'
import Login from "./components/Login";
import Signup from './components/signup';
import Home from './components/Home';
import ProtectedRoute from './components/protectedRoute';
import { BrowserRouter as Router, Routes, Route,Link } from 'react-router-dom';

import './App.css'

function App() {
  const [count, setCount] = useState(0)

  return (
    <Router>
      <Routes>
        <Route path="/" element={<Login />} />
        <Route path="/signup" element={<Signup />} />
        <Route path="/home"
          element={
            <ProtectedRoute>
              <Home />
            </ProtectedRoute>
          }
        />
      </Routes>
    </Router>

  );
}


export default App;

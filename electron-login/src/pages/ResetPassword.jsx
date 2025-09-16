import { useState } from "react";
import { useParams, useNavigate } from "react-router-dom";
import { resetPassword as apiResetPassword } from "../api/auth";

export default function ResetPassword() {
  const { token } = useParams();
  const navigate = useNavigate();
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const [success, setSuccess] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      const res = await apiResetPassword(token, password);
      if (res.detail === "Password reset successful") {
        setSuccess("Password reset! Redirecting to login...");
        setError("");
        setTimeout(() => navigate("/login"), 1500);
      } else {
        setError(res.detail || "Failed to reset password");
      }
    } catch (err) {
      setError("Server error");
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-100">
      <form onSubmit={handleSubmit} className="bg-white p-8 rounded shadow-md w-96">
        <h2 className="text-2xl font-bold mb-6 text-center">Reset Password</h2>
        {error && <p className="text-red-500 mb-4">{error}</p>}
        {success && <p className="text-green-500 mb-4">{success}</p>}
        <input type="password" placeholder="New Password" value={password} onChange={(e) => setPassword(e.target.value)} className="w-full p-3 mb-4 border rounded" required />
        <button type="submit" className="w-full p-3 bg-purple-600 text-white rounded hover:bg-purple-700">Reset Password</button>
      </form>
    </div>
  );
}

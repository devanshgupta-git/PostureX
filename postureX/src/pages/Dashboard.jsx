import { useEffect, useState } from "react";
import api from "../api/axios";

const Dashboard = () => {
  const [user, setUser] = useState(null);

  useEffect(() => {
    api.get("/user/me")
      .then((res) => setUser(res.data.user))
      .catch(() => {
        localStorage.removeItem("token");
        window.location.href = "/login";
      });
  }, []);

  return (
    <div>
      <h2>Dashboard</h2>
      {user ? <p>User ID: {user.userId}</p> : <p>Loading...</p>}
    </div>
  );
};

export default Dashboard;


import { useState, useRef, useEffect } from 'react';
import { API } from "./service/api.js";
import './App.css';

function App() {
  const idRef = useRef();
  const usernameRef = useRef();

  const [users, setUsers] = useState([]);
  const [search, setSearch] = useState("");

  // POST: Add user
  const handleUsers = async (e) => {
    e.preventDefault();

    const id = idRef.current.value.trim();
    const username = usernameRef.current.value.trim();

    if (!id || !username) {
      alert("Fill info");
      return;
    }

    try {
      const res = await API.post('/users', {
        id: id,
        username: username
      });

      alert(res.data.msg);

      idRef.current.value = "";
      usernameRef.current.value = "";

      await getAllUsers();

    } catch (error) {
      console.error(error.response?.data || error);
    }
  };

  // GET: Search user
  const handleSearch = async (e) => {
    setSearch(e.target.value);
  }
  
  // GET: Fetch all users
  const getAllUsers = async () => {
    try {
      const res = await API.get('/users');
      setUsers(res.data.info);
      
    } catch (error) {
      console.error(error);
    }
  };
  
  useEffect(() => {
    getAllUsers();
  }, []);
  
  const filterUsers = users.filter((u) =>
    u.username.toLowerCase().includes(search.toLowerCase())
  );

  return (
    <div className='main-container'>

      <div className="file-container">
        <h3>User-Info</h3>

        <form className='form-info' onSubmit={handleUsers}>
          <input type="text" placeholder='id' ref={idRef} />
          <input type="text" placeholder='username' ref={usernameRef} />
          <button type='submit'>Submit</button>
        </form>
      </div>

      <div className="search-container">
        <div className="file-container">
          <h3>Search:</h3>
          <input type="text" id="search" value={search} onChange={handleSearch}/>
        </div>
      </div>
      
      <div className="users-container">
        <table>
          <thead>
            <tr>
              <th>No</th>
              <th>ID</th>
              <th>Username</th>
            </tr>
          </thead>

          <tbody>
            {filterUsers.map((u, idx) => (
              <tr key={u.id}>
                <td>{idx + 1}</td>
                <td>{u.id}</td>
                <td>{u.username}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

    </div>
  );
}

export default App;

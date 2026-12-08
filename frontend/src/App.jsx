import './App.css'

function App() {
  return (
    <div className='main-container'>
      <div className="file-container">
        <h3>User-Info</h3>
        <form action="/users" className='form-info'>
          <input type="text" name="id" placeholder='id'/>
          <input type="text" name="username" placeholder='username'/>
          <button type='submit'>Submit</button>
        </form>
      </div>
    </div>
  )
}

export default App

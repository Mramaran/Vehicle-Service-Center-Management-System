# 🚀 Quick Start Guide - Vehicle Service Center API

## For Complete Beginners

### What is this project?
This is a **backend server** for a vehicle service center. Think of it as the "brain" that:
- Stores information about customers and their cars
- Keeps track of service appointments
- Handles all the data management

### What do I need?
1. **Python 3.8+** installed on your computer
2. **10 minutes** of your time
3. **A web browser** to test the API

---

## 🎯 Step-by-Step Setup (5 Easy Steps)

### Step 1️⃣: Open Command Prompt / Terminal
- **Windows**: Press `Win + R`, type `cmd`, press Enter
- **Mac**: Press `Cmd + Space`, type `terminal`, press Enter

### Step 2️⃣: Go to the Project Folder
```bash
cd "D:\AI Lab\Vehicle\Backend"
```

### Step 3️⃣: Create a Virtual Environment
This creates an isolated space for our project.
```bash
python -m venv venv
```

Wait for it to finish... ⏳

### Step 4️⃣: Activate the Virtual Environment
**On Windows:**
```bash
venv\Scripts\activate
```

**On Mac/Linux:**
```bash
source venv/bin/activate
```

You should see `(venv)` appear at the beginning of your command line.

### Step 5️⃣: Install Required Packages
```bash
pip install -r requirements.txt
```

This will download all the tools we need. Takes about 1-2 minutes. ☕

---

## ▶️ Run the Server

Type this command:
```bash
uvicorn app.main:app --reload
```

**You should see:**
```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete.
```

🎉 **Congratulations! Your server is running!**

---

## 🧪 Test Your API

### Option 1: Use Your Browser (Easiest)
1. Open your web browser
2. Go to: **http://127.0.0.1:8000/docs**
3. You'll see a beautiful page with all your API endpoints!
4. Click on any endpoint (like `POST /customers`)
5. Click "Try it out"
6. Fill in the example data
7. Click "Execute"
8. See the results! ✨

### Option 2: Use the Alternative Docs
Go to: **http://127.0.0.1:8000/redoc**

---

## 📝 Try Your First API Call

Let's create a customer!

### Using the Browser Interface (/docs):
1. Go to http://127.0.0.1:8000/docs
2. Find **POST /customers** (it has a green color)
3. Click on it to expand
4. Click the **"Try it out"** button
5. You'll see example JSON. Change it to:
```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "phone": "1234567890",
  "address": "123 Main Street"
}
```
6. Click **"Execute"**
7. Scroll down to see the response!

---

## 🎓 Understanding What You Built

### The File Structure Explained (for Beginners):

```
Backend/
├── app/                    # Main application folder
│   ├── main.py            # 🏠 The entry point - starts everything
│   ├── configuration/     # ⚙️ Settings (like database location)
│   ├── models/            # 📋 Defines database tables
│   ├── schemas/           # ✅ Validates incoming data
│   ├── crud/              # 📝 Does the actual work (Create, Read, Update, Delete)
│   ├── routers/           # 🛣️ Defines API endpoints (URLs)
│   └── database/          # 🗄️ Connects to the database
```

### How Does It Work?

**When you create a customer:**
1. You send data to: `POST /customers`
2. `router_customers.py` receives it
3. `schema_customers.py` checks if data is valid
4. `crud_customers.py` saves it to database
5. `model_customers.py` knows how to structure it
6. Response is sent back to you!

---

## 🛠️ Troubleshooting

### Problem: "Command not found: uvicorn"
**Solution:** Make sure you:
1. Activated the virtual environment (Step 4)
2. Installed the requirements (Step 5)

### Problem: "Port 8000 is already in use"
**Solution:** Stop the server (press `Ctrl+C`) or use a different port:
```bash
uvicorn app.main:app --reload --port 8001
```
Then use: http://127.0.0.1:8001/docs

### Problem: "Module not found"
**Solution:** Make sure you're in the right directory and installed requirements:
```bash
cd "D:\AI Lab\Vehicle\Backend"
pip install -r requirements.txt
```

---

## 📚 What Can You Do With This API?

### Customers
- ✅ Add new customers
- 📋 See all customers
- 🔍 Search for customers
- ✏️ Update customer info
- ❌ Delete customers

### Vehicles
- 🚗 Add vehicles to customer accounts
- 📋 View all vehicles
- 🔍 Filter by make/model/year
- ✏️ Update vehicle details
- ❌ Remove vehicles

### Bookings
- 📅 Schedule service appointments
- 📊 See all bookings
- 🔍 Filter by status or date
- ⏰ View upcoming bookings (next 7 days)
- ✏️ Update booking status
- ❌ Cancel bookings

---

## 🎉 Next Steps

Now that your API is running:

1. **Explore the Docs:** http://127.0.0.1:8000/docs
2. **Try Different Endpoints:** Create vehicles, bookings, etc.
3. **Check the Database:** Look in `D:\AI Lab\Vehicle\DataBase\` for the database file
4. **Read the Code:** Start with `app/main.py` and work your way through

---

## 💡 Pro Tips

### To Stop the Server:
Press `Ctrl + C` in the terminal

### To Start Again:
```bash
uvicorn app.main:app --reload
```

### To Deactivate Virtual Environment:
```bash
deactivate
```

### To See All Endpoints:
Visit http://127.0.0.1:8000/docs

---

## 🆘 Still Need Help?

Remember:
- Read error messages carefully
- Check if the server is running
- Make sure you're in the right directory
- Verify all packages are installed

**The most important thing:** Don't be afraid to try things! You can't break anything - the database can be deleted and recreated anytime.

---

## 🎓 Want to Learn More?

- **FastAPI Tutorial:** https://fastapi.tiangolo.com/tutorial/
- **Python for Beginners:** https://www.python.org/about/gettingstarted/
- **REST API Concepts:** https://restfulapi.net/

---

**Happy Learning! You're doing great! 🌟**

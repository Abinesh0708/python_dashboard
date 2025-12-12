# 📊 Professional Business Dashboard

An interactive Python-based dashboard built with **Streamlit** and **Plotly**. This application visualizes sales data with key performance indicators (KPIs) and dynamic charts.

## 🚀 Features

- **Interactive Sidebar**: Filter data by Region (North, South, East, West) and Category.
- **Real-time Metrics**: View Total Sales, Total Profit, Average Sales, and Profit Margins.
- **Dynamic Visualizations**:
  - 📈 **Sales Over Time**: Line chart tracking daily performance.
  - 🥧 **Category Distribution**: Interactive pie chart.
  - 📊 **Regional Sales**: Bar chart comparing regions.
  - 📉 **Profit vs. Sales**: Scatter plot showing correlation.
- **Data Inspection**: Expandable view of the raw dataset.

---

## � Development

### Technologies Used
- **Streamlit**: For building the web application interface.
- **Pandas**: For data manipulation and analysis.
- **Plotly Express**: For creating interactive visualizations.
- **Python**: The core programming language.

### Project Structure
```text
├── app.py              # Main dashboard application code
├── requirements.txt    # Project dependencies
├── Procfile            # Deployment configuration (for Render/Heroku)
├── runtime.txt         # Python version configuration
└── README.md           # Project documentation
```

---

## �🛠️ Local Development Setup

Follow these steps to run the dashboard on your local machine.

### Prerequisites
- Python 3.8 or higher installed.

### Installation

1. **Clone the repository** (or navigate to your project folder):
   ```bash
   cd "path/to/project"
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   # Windows
   python -m venv venv
   .\venv\Scripts\activate

   # Mac/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

### Running the App

Execute the following command to start the Streamlit server:

```bash
streamlit run app.py
```

The application will automatically open in your default browser at `http://localhost:8501`.

---

## ☁️ Deployment

We recommend **Streamlit Community Cloud** for the easiest deployment experience.

### Option 1: Streamlit Community Cloud (Recommended)
1. Push this code to a public GitHub repository.
2. Sign up/Log in to [Streamlit Cloud](https://streamlit.io/cloud).
3. Click **"New app"**.
4. Select your repository, branch (e.g., `main`), and the file path (`app.py`).
5. Click **"Deploy"**.

### Option 2: Render/Heroku
This project includes a `Procfile` and `runtime.txt` for deployment on platforms like Render or Heroku.

1. Create a new Web Service on [Render](https://render.com/).
2. Connect your GitHub repository.
3. Use the following settings:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `streamlit run app.py --server.port=$PORT --server.address=0.0.0.0`
4. Deploy.

### Note on Vercel
> ⚠️ **Not Recommended**: Vercel is designed for serverless functions, while Streamlit requires a persistent WebSocket connection. Deploying to Vercel often leads to timeout issues or endless loading screens.

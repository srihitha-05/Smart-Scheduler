# Smart Job Scheduler

A full-stack web application that implements and compares **Greedy** and **Dynamic Programming** algorithms for job scheduling optimization.

![Smart Job Scheduler](screenshot.png)

## Features

- **Dual Algorithm Implementation**: Compare Greedy and Dynamic Programming approaches side-by-side
- **Interactive Dashboard**: Modern, responsive UI for job input and visualization
- **Multiple Input Methods**: Manual entry, CSV upload, random job generation
- **Rich Visualizations**: Profit comparison charts, DP table visualization, timeline/Gantt charts
- **Performance Metrics**: Execution time tracking and efficiency analysis
- **REST API**: Clean C++ backend with JSON data exchange

## Architecture

```
Smart Job Scheduler
├── Backend (C++)
│   ├── scheduler.cpp    # Greedy & DP algorithms
│   ├── api.cpp          # Crow REST API
│   ├── job.cpp          # Job data model
│   └── utils.cpp        # CSV/JSON utilities
│
└── Frontend (HTML/CSS/JS)
    ├── index.html       # Main interface
    ├── styles.css       # Modern styling
    └── app.js           # Application logic + Chart.js
```

## Algorithm Comparison

| Aspect | Greedy | Dynamic Programming |
|--------|--------|---------------------|
| **Strategy** | Sort by profit, fill latest slots | 0/1 Knapsack with deadline constraint |
| **Time Complexity** | O(n log n + n×D) | O(n×D) |
| **Space Complexity** | O(D) | O(D) |
| **Optimal** | Only for unit duration | Always optimal |
| **Speed** | Faster | Slower but precise |

**Where D = maximum deadline**

## Tech Stack

### Backend
- **C++17** with OOP design
- **Crow** - Header-only C++ web framework
- **CMake** - Build system
- **JSON** - Data exchange format

### Frontend
- **HTML5** - Semantic markup
- **CSS3** - Modern styling with CSS Grid/Flexbox
- **JavaScript (ES6+)** - Application logic
- **Chart.js** - Data visualization

## Quick Start

### Prerequisites

- C++17 compatible compiler (GCC 7+, MSVC 2017+, Clang 5+)
- CMake 3.10+
- Python 3 (for simple HTTP server)

### Installation

1. **Clone and setup Crow dependency:**
```bash
git clone <repository-url>
cd smart-job-scheduler

# Download Crow (single header library)
mkdir -p backend/third_party/crow/include
cd backend/third_party/crow/include
curl -O https://raw.githubusercontent.com/CrowCpp/Crow/master/include/crow.h
cd ../../../..
```

2. **Build the backend:**
```bash
cd backend
mkdir build && cd build
cmake ..
cmake --build .
```

3. **Start the backend server:**
```bash
./scheduler
# Server runs on http://localhost:8080
```

4. **Start the frontend:**
```bash
cd frontend
python -m http.server 3000
# Open http://localhost:3000 in your browser
```

### Windows Build

```cmd
cd backend
mkdir build && cd build
cmake .. -G "Visual Studio 17 2022"
cmake --build . --config Release
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Health check |
| POST | `/schedule/greedy` | Run greedy algorithm |
| POST | `/schedule/dp` | Run DP algorithm |
| POST | `/schedule/compare` | Compare both algorithms |
| POST | `/jobs/parse-csv` | Parse CSV to JSON |
| POST | `/jobs/generate` | Generate random jobs |
| GET | `/jobs/sample` | Get sample test data |

### Example API Request

```bash
curl -X POST http://localhost:8080/schedule/greedy \
  -H "Content-Type: application/json" \
  -d '{
    "jobs": [
      {"id": 1, "deadline": 4, "profit": 70, "duration": 1},
      {"id": 2, "deadline": 2, "profit": 60, "duration": 1}
    ]
  }'
```

## Sample Test Data

```csv
id,deadline,profit,duration
1,4,70,1
2,2,60,1
3,4,50,1
4,3,40,1
5,1,30,1
6,4,20,1
7,6,10,2
8,3,80,1
9,5,90,2
10,2,100,1
```

## Project Structure

```
smart-job-scheduler/
├── backend/
│   ├── include/           # Header files
│   │   ├── job.h         # Job class definition
│   │   ├── scheduler.h   # Algorithm interfaces
│   │   └── utils.h       # Utility functions
│   ├── src/              # Implementation files
│   │   ├── job.cpp
│   │   ├── scheduler.cpp # Greedy & DP implementations
│   │   ├── utils.cpp
│   │   └── api.cpp       # REST API routes
│   ├── third_party/      # External dependencies
│   └── CMakeLists.txt
│
├── frontend/
│   ├── index.html        # Main page
│   ├── styles.css        # Styles
│   └── app.js            # Frontend logic
│
└── README.md
```

## Algorithm Details

### Greedy Algorithm
```cpp
// 1. Sort jobs by profit (descending)
// 2. For each job, find latest available slot before deadline
// 3. Schedule job if slot found
// Time: O(n log n + n×D), Space: O(D)
```

**Best for**: Quick approximations, unit duration jobs

### Dynamic Programming
```cpp
// 1. Sort jobs by deadline
// 2. dp[t] = max profit with time limit t (0/1 knapsack)
// 3. Backtrack to find selected jobs
// Time: O(n×D), Space: O(D)
```

**Best for**: Optimal solutions, varying job durations

## Key Differences

| Scenario | Greedy Result | DP Result |
|----------|--------------|-----------|
| All jobs duration=1 | Optimal | Optimal |
| Mixed durations | May be suboptimal | Optimal |
| Large datasets | Faster | Slower |
| Need exact answer | No | Yes |

## Performance Tips

1. **For small datasets (<50 jobs)**: Use DP for optimal results
2. **For large datasets (>1000 jobs)**: Use Greedy for speed
3. **When durations vary**: DP provides better solutions
4. **For real-time scheduling**: Greedy is more responsive

## License

MIT License - Feel free to use and modify!

## Acknowledgments

- **Crow** - Fast and easy C++ web framework
- **Chart.js** - Beautiful JavaScript charts
- Classic job sequencing with deadline algorithm research

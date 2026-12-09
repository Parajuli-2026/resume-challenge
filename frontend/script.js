const API_URL = "https://g25bj4w87d.execute-api.us-east-1.amazonaws.com/count";

    async function updateCounter() {
      const counterEl = document.getElementById("visitor-count");
      const cachedCount = sessionStorage.getItem("site_visitor_count");

      if (cachedCount) {
        counterEl.textContent = cachedCount;
        return;
      }

      try {
        const response = await fetch(API_URL, { method: "POST" });
        if (!response.ok) throw new Error("Network error");
        const data = await response.json();
        
        counterEl.textContent = data.views;
        sessionStorage.setItem("site_visitor_count", data.views);
      } catch (err) {
        console.error("Counter error:", err);
        counterEl.textContent = "Unavailable";
      }
    }

    updateCounter();
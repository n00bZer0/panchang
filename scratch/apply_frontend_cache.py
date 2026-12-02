# -*- coding: utf-8 -*-
with open("templates/index.html", "r", encoding="utf-8") as f:
    text = f.read()

# 1. Add client-side caches before loadDaily
target_caches = """  const cityName  = isCustomLoc ? selectedCityLabel : CITIES[cityIdx].name;

  // Fetch Daily Data"""

replacement_caches = """  const cityName  = isCustomLoc ? selectedCityLabel : CITIES[cityIdx].name;

  // Fast Client-Side In-Memory Caches
  const dailyCache = React.useRef({});
  const monthlyCache = React.useRef({});
  const vratsCache = React.useRef({});
  const yearlyCache = React.useRef({});

  // Fetch Daily Data"""

if "dailyCache = React.useRef({})" not in text:
    text = text.replace(target_caches, replacement_caches, 1)

# 2. Update loadDaily to check cache
old_load_daily = """  // Fetch Daily Data
  const loadDaily = async (targetDate = date) => {
    setLoading(true);
    try {
      const res = await fetch('/api/panchang', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          date: targetDate,
          lat: activeLat,
          lon: activeLon,
          timezone: activeTz
        })
      });
      const json = await res.json();
      if (json.success) setDailyData(json.data);
    } catch (e) {
      console.error(e);
    } finally {
      setLoading(false);
    }
  };"""

new_load_daily = """  // Fetch Daily Data
  const loadDaily = async (targetDate = date) => {
    const cKey = `${targetDate}_${activeLat}_${activeLon}`;
    if (dailyCache.current[cKey]) {
      setDailyData(dailyCache.current[cKey]);
      return;
    }
    setLoading(true);
    try {
      const res = await fetch('/api/panchang', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          date: targetDate,
          lat: activeLat,
          lon: activeLon,
          timezone: activeTz
        })
      });
      const json = await res.json();
      if (json.success) {
        dailyCache.current[cKey] = json.data;
        setDailyData(json.data);
      }
    } catch (e) {
      console.error(e);
    } finally {
      setLoading(false);
    }
  };"""

text = text.replace(old_load_daily, new_load_daily, 1)

# 3. Update loadMonthly to check cache
old_load_monthly = """  // Fetch Monthly Data
  const loadMonthly = async () => {
    setLoading(true);
    try {
      const res = await fetch('/api/monthly', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          year: monthYear.year,
          month: monthYear.month,
          lat: activeLat,
          lon: activeLon,
          timezone: activeTz
        })
      });
      const json = await res.json();
      if (json.success) setMonthlyData(json.data);
    } catch (e) {
      console.error(e);
    } finally {
      setLoading(false);
    }
  };"""

new_load_monthly = """  // Fetch Monthly Data
  const loadMonthly = async () => {
    const cKey = `${monthYear.year}_${monthYear.month}_${activeLat}_${activeLon}`;
    if (monthlyCache.current[cKey]) {
      setMonthlyData(monthlyCache.current[cKey]);
      return;
    }
    setLoading(true);
    try {
      const res = await fetch('/api/monthly', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          year: monthYear.year,
          month: monthYear.month,
          lat: activeLat,
          lon: activeLon,
          timezone: activeTz
        })
      });
      const json = await res.json();
      if (json.success) {
        monthlyCache.current[cKey] = json.data;
        setMonthlyData(json.data);
      }
    } catch (e) {
      console.error(e);
    } finally {
      setLoading(false);
    }
  };"""

text = text.replace(old_load_monthly, new_load_monthly, 1)

# 4. Update loadVrats to check cache
old_load_vrats = """  // Fetch Vrats Calendar Data
  const loadVrats = async () => {
    setLoading(true);
    try {
      const res = await fetch('/api/vrats-calendar', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          year: monthYear.year,
          lat: activeLat,
          lon: activeLon,
          timezone: activeTz
        })
      });
      const json = await res.json();
      if (json.success) setVratsData(json.data);
    } catch (e) {
      console.error(e);
    } finally {
      setLoading(false);
    }
  };"""

new_load_vrats = """  // Fetch Vrats Calendar Data
  const loadVrats = async () => {
    const cKey = `${monthYear.year}_${activeLat}_${activeLon}`;
    if (vratsCache.current[cKey]) {
      setVratsData(vratsCache.current[cKey]);
      return;
    }
    setLoading(true);
    try {
      const res = await fetch('/api/vrats-calendar', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          year: monthYear.year,
          lat: activeLat,
          lon: activeLon,
          timezone: activeTz
        })
      });
      const json = await res.json();
      if (json.success) {
        vratsCache.current[cKey] = json.data;
        setVratsData(json.data);
      }
    } catch (e) {
      console.error(e);
    } finally {
      setLoading(false);
    }
  };"""

text = text.replace(old_load_vrats, new_load_vrats, 1)

# 5. Update loadYearly to check cache
old_load_yearly = """  // Fetch Yearly Data
  const loadYearly = async () => {
    setLoading(true);
    try {
      const res = await fetch('/api/yearly', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          year: monthYear.year,
          lat: activeLat,
          lon: activeLon,
          timezone: activeTz
        })
      });
      const json = await res.json();
      if (json.success) setYearlyData(json.data);
    } catch (e) {
      console.error(e);
    } finally {
      setLoading(false);
    }
  };"""

new_load_yearly = """  // Fetch Yearly Data
  const loadYearly = async () => {
    const cKey = `${monthYear.year}_${activeLat}_${activeLon}`;
    if (yearlyCache.current[cKey]) {
      setYearlyData(yearlyCache.current[cKey]);
      return;
    }
    setLoading(true);
    try {
      const res = await fetch('/api/yearly', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          year: monthYear.year,
          lat: activeLat,
          lon: activeLon,
          timezone: activeTz
        })
      });
      const json = await res.json();
      if (json.success) {
        yearlyCache.current[cKey] = json.data;
        setYearlyData(json.data);
      }
    } catch (e) {
      console.error(e);
    } finally {
      setLoading(false);
    }
  };"""

text = text.replace(old_load_yearly, new_load_yearly, 1)

# 6. Update useEffect dependency array to include date and month
old_use_effect = """  useEffect(() => {
    if (tab === 'daily') loadDaily(date);
    else if (tab === 'monthly') loadMonthly();
    else if (tab === 'vrats') loadVrats();
    else if (tab === 'yearly') loadYearly();
  }, [tab, cityIdx, isCustomLoc, customLat, customLon, customTz, monthYear.year]);"""

new_use_effect = """  useEffect(() => {
    if (tab === 'daily') loadDaily(date);
    else if (tab === 'monthly') loadMonthly();
    else if (tab === 'vrats') loadVrats();
    else if (tab === 'yearly') loadYearly();
  }, [tab, date, cityIdx, isCustomLoc, customLat, customLon, customTz, monthYear.year, monthYear.month]);"""

text = text.replace(old_use_effect, new_use_effect, 1)

# 7. Update date input onChange to loadDaily immediately
old_date_input = """<input type="date" value={date} onChange={e => setDate(e.target.value)} className="form-input"/>"""
new_date_input = """<input type="date" value={date} onChange={e => { const nd = e.target.value; setDate(nd); if (tab === 'daily') loadDaily(nd); }} className="form-input"/>"""

text = text.replace(old_date_input, new_date_input, 1)

with open("templates/index.html", "w", encoding="utf-8") as f:
    f.write(text)

print("Client-side caching and date sync successfully applied to templates/index.html!")

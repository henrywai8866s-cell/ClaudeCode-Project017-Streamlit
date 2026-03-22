# Section 10: Building Internal Streamlit Tools

## Demo Scenario

This is the closer. The moment where the analyst becomes the analyst who builds things. The moment a request that would normally trigger "oh no, this is going to interrupt my work" becomes "sure, I'll build a tool for that."

---

## PHASE 1: Customer Lookup Tool

### Prompt

*Camera: Show customer_data.csv on screen. Suggest the scenario: "My team keeps asking me to look up customer info. It's interrupting my actual work."*

"I have customer_data.csv with customer information across all my accounts. My team is constantly asking me to look up specific customer details — their tier, health score, contract end date, open tickets, etc.

Instead of being the bottleneck, I want to build them a Streamlit app where they can:

1. **Search functionality**: Search by Company Name OR Customer ID (case-insensitive, substring match)
2. **Customer card**: When they find a customer, display a nicely formatted customer detail card with all fields
3. **Filtering**: Below the search results, include filters for:
   - Tier (Gold/Silver/Bronze multi-select)
   - Region (multi-select)
4. **Full table view**: Show the filtered list of all customers in a clean table format

Make it professional and intuitive — my sales team should be able to use it immediately. Save it as customer_lookup.py"

### Expected Claude Code Output

Claude should:
- Create a functional Streamlit app
- Use st.columns() for layout
- Include search logic (case-insensitive matching)
- Create a styled customer "card" showing:
  - Company Name, Industry, Tier (with color coding)
  - Account Owner, Contact Health Score
  - Contract Value, Contract End Date
  - Last Activity, Open Tickets, NPS Score
  - Region
- Include sidebar filters for Tier and Region
- Display filtered data in st.dataframe() or st.table()
- Use colors/emojis strategically (gold emoji for Gold tier, etc.)
- Add helpful messages ("No customers match your search" / "Search for a customer above")
- Make it interactive and responsive

---

## PHASE 2: Adding Analytics Dashboard Tab

### Prompt (Follow-up, shown on camera after Phase 1 is running)

*Camera: Show the lookup tool running in browser. Sales team using it, looking up customers.*

"Great, the team loves it. But now I want to add a second tab that shows management insights. Add a 'Dashboard' tab to the app that displays:

1. **Metrics row**: Cards showing:
   - Total Customers
   - Total Contract Value (AUM)
   - Average Health Score
   - Customers at Risk (Health Score ≤ 6)

2. **Charts**:
   - Customers by Tier (pie or donut chart, show count)
   - Average Health Score by Region (bar chart)
   - Contracts expiring in next 90 days (show as a simple list or bar chart with company names)

3. **Health Score distribution**: Show which customers are in green (8-10), yellow (5-7), red (<5) zones

Make it visually distinct from the lookup tool. This should be executive-ready."

### Expected Claude Code Output

Claude should:
- Add a second page/tab using st.tabs() or st.radio()
- Create metric cards (using st.metric() or custom cards with background color)
- Generate charts using Plotly or Altair for interactivity
- Calculate contracts expiring in next 90 days from today
- Color-code health status (green/yellow/red)
- Use conditional formatting for visual storytelling
- Ensure the dashboard is clean and executive-presentable
- Add helpful annotations ("12 customers with at-risk health scores")

---

## On-Camera Talking Points

### Setup Phase (45 seconds)

*Camera shows someone asking a question off-camera*

"This is what happens every day. Someone needs a quick lookup. 'Hey, what's the contract value for Acme?' 'When does that customer's contract end?' 'How's their health?'"

"Right now, I'm the bottleneck. I open the spreadsheet, I dig through it, I tell them."

"What if they could look it up themselves?"

---

### Build Phase - Part 1 (90 seconds)

"So I'm going to ask Claude to build me a lookup tool."

[Show the prompt being entered]

"Basic requirements: search by name or ID, show customer details, filter by tier and region."

[Show Claude Code running]

"This is going to take more than 30 seconds. Streamlit apps have more complexity than a static dashboard. But let's see..."

[Claude finishes]

"Here's the app."

---

### Reveal Phase - Part 1 (120 seconds)

*Camera: Open the Streamlit app in browser*

"This is now running on my laptop. My team could access this."

[Show search functionality working]

"Acme Corporation. Details pop up instantly."

[Show customer card]

"Contract value: $250K. Health score: 9. Open tickets: 0. The team can get answers immediately without asking me."

[Show filtering]

"They can filter by tier, by region, browse the full list."

[Spend 30-40 seconds just showing the tool in action]

"This is what I'm talking about. The analyst didn't disappear. They built the system that answers the questions."

---

### Build Phase - Part 2 (60 seconds)

*Camera back to prompt*

"Now one more ask: the executive dashboard."

[Show the follow-up prompt]

"Add a second tab with metrics, charts, contract expiry tracking."

[Show Claude Code running]

[App updates]

---

### Reveal Phase - Part 2 (90 seconds)

*Camera: Show the dashboard tab*

"Here's the executive view."

[Show metrics row]

"Total customers: 50. Total contract value: $5.8M. Average health score: 7.2. At-risk customers: 8."

[Show pie chart]

"Tier distribution: mostly Gold and Silver, some Bronze accounts we need to upgrade or churn."

[Show bar chart]

"Health score by region: North America is solid. Latin America is struggling. That's a flag."

[Show expiring contracts]

"Contracts expiring in the next 90 days: These are our renewal conversations for April-June."

[Spend 20-30 seconds showing the dashboard]

---

### The Big Moment (60 seconds)

"Let's step back for a second. What just happened here?"

[Camera: Back to host, looking directly at camera]

"I started with a spreadsheet. I asked Claude Code to build a tool. In about a minute of prompting, I have an application."

"Not a prototype. An actual application. That my team can use right now."

"I didn't write a line of Python. I don't know the Streamlit API. I don't need to."

"I just needed to know what I wanted."

[Pause]

"And that's the transformation."

---

### The Closing (60 seconds)

"Six months ago, this is what it looked like to be an analyst:"

[Show a busy desk, papers, person looking stressed]

"Take a request. Open a spreadsheet. Do the work. Give the answer. Move on. Wait for the next question."

"You're a service. A lookup engine. And everyone wants your time."

"Six months from now, this is what it looks like:"

[Show the Streamlit app on a monitor, people using it independently]

"You built the system. You're not the bottleneck anymore. People get their own answers. You're not interrupted. You move on to the analysis that matters."

"That's not just a tool. That's a career transformation."

[Pause]

"And if this changed how you think about what's possible with Claude Code..."

[Transition to CTA]

---

## Video Editing Notes

### Visual Strategy

1. **Setup**: Montage of people asking questions (quick cuts, maybe 10-15 seconds)
2. **Build 1**: Show Claude Code terminal, maybe 20-30 seconds
3. **Reveal 1 - Lookup**: App opening, search working, customer card appearing, filters being applied. 60-90 seconds. This should feel smooth and responsive.
4. **Build 2**: Show second prompt. Quick, 15 seconds.
5. **Reveal 2 - Dashboard**: Dashboard rendering, metrics cards populating, charts drawing. 60 seconds.
6. **Reflection**: Host directly to camera, talking about the transformation. 90 seconds total (setup + big moment + closing)

### Pacing

- Setup: Natural, relatable pace (these are real conversations)
- Build: Fast, energetic (see how quick this is?)
- Reveal: Medium, luxurious (spend time on the output)
- Reflection: Slow, thoughtful (let the meaning sink in)

### Visual Contrast

- Before (messy, reactive): Spreadsheet, person at desk, interruption montage
- After (clean, proactive): Streamlit app, people self-serving, person focused on work

The visual should show independence and autonomy, not dependency.

### Audio/Music

- Setup: Ambient, slightly frazzled (representing daily chaos)
- Build: Energetic, upbeat
- Reveal: Clean, professional (the tool is the focus)
- Reflection: Slow, introspective, warm
- The moment "That's not just a tool. That's a career transformation": Subtle emphasis, maybe a slight musical swell

### Graphics/Overlays

- During reveal: Callouts showing what each component does
  - "Search: Case-insensitive, instant results"
  - "Health Score: Color-coded for risk"
  - "Filters: Narrow down to relevant customers"
- During dashboard reveal:
  - Metric cards with icons
  - Chart labels highlighting key insights
  - "Expiring Contracts" section highlighted in warning colors
- Maybe a counter showing "Tool built in: 2 minutes, 15 seconds" (or whatever is realistic)

---

## Section Purpose & Key Message

**Purpose**: This is the closer. The moment where the proposition "Claude Code can help you work faster" becomes "Claude Code can help you build a different career."

**Key Message**: "You built the system. You're not the bottleneck anymore."

**Emotional Arc**:
- Setup: Recognition ("Yeah, this is what I deal with")
- Build: Excitement ("Wait, Claude is doing this?")
- Reveal: Satisfaction ("Oh wow, this actually works and looks professional")
- Reflection: Transformation ("This is bigger than a tool. This is about how I work")

**Career Hook**: This is where the analyst becomes the analyst who builds. Not the analyst who answers questions. The analyst who builds systems that scale their knowledge.

---

## The Underlying Promise

By the end of this section, the viewer should think:

"I could build this for my team. Today. Right now. Without knowing how to code."

"And when I do, I'm not just saving time. I'm changing how my team operates."

"I'm freeing myself from interruptions. I'm building leverage. I'm becoming more valuable."

That's the emotional and career arc this section closes on.

---

## Technical Notes

The Streamlit app should:
- Run locally with `streamlit run customer_lookup.py`
- Use session state if needed for performance
- Include proper filtering logic
- Have readable, clean styling
- Use st.write() and st.dataframe() for data display
- Include st.metric() cards for KPIs
- Use Plotly for charts (more professional than Altair for this use case)
- Calculate date logic correctly ("next 90 days" from today's date)
- Handle edge cases (no search results, empty filters, etc.)

---

## Follow-Up Ideas (Not in Video)

These can be mentioned as "what you could do next":

1. "Add authentication so each user only sees their accounts"
2. "Connect to a live database so the data updates automatically"
3. "Add email alerts: 'Your high-risk customers this week'"
4. "Create a deal pipeline tracker based on contract end dates"
5. "Build a customer health report that goes to Slack every Monday"

This plants seeds for moving from "internal tool" to "data application infrastructure."

---

## This Is The Finale

This section should feel like the crescendo of the video. Not the loudest or flashiest, but the most meaningful. The moment where all the previous sections (documentation, dashboards, automation) come together into a statement:

"You're not just a faster analyst. You're a different kind of analyst."

That's the emotional landing.

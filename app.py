import streamlit as st
st.markdown("""
    <style>
        /* Hide Streamlit warning / info boxes */
        .stAlert {
            display: none !important;
        }
    </style>
""", unsafe_allow_html=True)

# Custom global style for font size and readability
st.markdown("""
    <style>
        html, body, [class*="css"]  {
            font-size: 19px !important;    /* controls overall body text size */
            font-family: 'Georgia', serif; /* makes text elegant and readable */
            line-height: 1.6;              /* improves paragraph spacing */
        }
        h1, h2, h3, h4 {
            color: #14375d;                /* Nightingale blue tone */
            font-weight: 600;
        }
        h2, h3, h4 {
            font-size: 22px !important;    /* slightly reduce subheading size */
        }
    </style>
""", unsafe_allow_html=True)

st.set_page_config(
    page_title="Florence Nightingale Data Story",
    layout="wide"
)

# ---- Custom page styling (CSS) ----
st.markdown("""
<style>
/* make page background softer */
body {
    background-color: #fafafa;
    font-family: "Georgia"", system-ui, -apple-system, BlinkMacSystemFont, sans-serif;
    color: #222;
}
/* Main title (h1) */
h1 {
    text-align: center;
    color: #1a1a1a;
    font-size: 1.8rem; /* reduce main title size if you want */
}
h1 {
    text-align: center;
    color: #1a1a1a;
    font-size: 1.8rem;
    margin-top: -25px;     /* move title upward */
}
/* Remove Streamlit’s default centered white panel */
[data-testid="stAppViewContainer"] > .main {
    background-color: transparent;     /* remove white background */
    padding-top: 0rem !important;      /* reduce top space */
    padding-left: 0rem !important;
    padding-right: 0rem !important;
}

/* Stretch content to full width */
.block-container {
    padding: 0rem 2rem 2rem 2rem !important;  /* remove side padding */
    max-width: 100% !important;
}

/* Optional – set overall background color */
body, .stApp {
    background-color: #f8f9fa;  /* subtle off-white */
}

/* Optional – make title look elegant */
h1 {
    font-size: 1.9rem;
    text-align: center;
    color: #1a1a1a;
    margin-top: -35px;
    letter-spacing: 0.5px;
    font-weight: 700;
}

/* Subheadings (h2 and h3) */
h2, h3 {
    color: #2b2b2b;
    font-size: 1.2rem;   /* reduce size of subheadings */
    font-weight: 600;
    margin-top: 1.5rem;
}

/* Normal text (paragraphs) */
.report-section p, p {
    font-size: 1rem;     /* smaller or larger as you prefer */
    color: #444;
    font-family: "Georgia", serif;
    line-height: 1.9;
}

/* wrap main content in a centered card */
.report-section {
    background: #ffffff;
    border-radius: 16px;
    padding: 2rem 2.5rem;
    margin-bottom: 2rem;
    box-shadow: 0 8px 24px rgba(0,0,0,0.05);
    max-width: 900px;
    margin-left: auto;
    margin-right: auto;
    line-height: 2;
}

/* headings */
.report-section h1 {
    font-size: 1.3rem;
    font-weight: 600;
    color: #0a2a66;
    margin-bottom: 0.5rem;
}
/* Make subheadings smaller */
h2, h3, h4 {
    font-size: 1rem !important;   /* force smaller size */
    color: #2a2a2a;
    font-weight: 600;
    margin-top: 1.2rem;
}
/* Numbered or bullet lists */
ul, ol {
    font-size: 1rem !important;
    font-family: "Georgia", serif;
    color: #444;
    line-height: 1.6;
}


.report-section p {
    font-size: 1.2rem;
    font-family: "Georgia", serif;
    color: #444;
    line-height: 1.7;
}


.report-section .subtle {
    color: #555;
    font-size: 0.9rem;
    margin-top: -0.5rem;
    margin-bottom: 1rem;
}

/* image container */
.image-frame {
    background: #f5f7fa;
    border: 1px solid #dbe2f0;
    border-radius: 12px;
    padding: 1rem;
    text-align: center;
    margin-top: 1rem;
    margin-bottom: 1rem;
}
/* Remove Streamlit’s default white container padding */
main > div {
    padding-top: 0rem !important;
}

/* Optional: make the entire background uniform */
.stApp {
    background-color: #ffffff;  /* white background for full page */
}

/* Optional: if you want a bit of contrast (light grey) */
body {
    background-color: #f9f9f9;
}

.image-caption {
    font-size: 0.8rem;
    color: #444;
    margin-top: 0.5rem;
    line-height: 1.4;
}
</style>
""", unsafe_allow_html=True)
st.markdown("""
    <style>
        /* Global font adjustments */
        html, body, [class*="css"]  {
            font-size: 18px !important;
            font-family: 'Georgia', serif;
            line-height: 1.6;
        }

        h1, h2, h3, h4 {
            color: #14375d;
            font-weight: 600;
        }

        h2, h3, h4 {
            font-size: 22px !important;
        }

        /* REMOVE extra spacing between components */
        section.main > div {
            padding-top: 0rem !important;
            padding-bottom: 0rem !important;
        }

        .block-container {
            padding-top: 1rem !important;
            padding-bottom: 1rem !important;
            margin-bottom: 0rem !important;
        }

        /* Remove spacing added after Plotly/iframe charts */
        iframe {
            margin-top: 0 !important;
            margin-bottom: -40px !important;
            padding: 0 !important;
            display: block;
        }

        div[data-testid="stVerticalBlock"] > div {
            margin-bottom: 0rem !important;
            padding-bottom: 0rem !important;
        }

        /* Force paragraphs to sit closer to charts */
        p {
            margin-top: 0.4rem !important;
            margin-bottom: 0.4rem !important;
        }
    </style>
""", unsafe_allow_html=True)



# ---- CONTENT STARTS HERE ----
st.markdown('<div class="report-section">', unsafe_allow_html=True)

# Title / intro
st.markdown(
    """
    <h1 style="
        text-align: center;
        color: #1a1a1a;
        font-size: 2.5rem;
        margin-top: -40px;      /* moves it upward */
        margin-bottom: 10px;    /* small space below */
    ">
    Florence Nightingale’s coxcomb (1854–1856)
    </h1>
    """,
    unsafe_allow_html=True
)


st.write("""
Florence Nightingale created a coxcomb chart, also known as a rose diagram, to visualize the deaths of soldiers during the Crimean War. The purpose of this was to help demonstrate that most soldiers died from preventable diseases due to poor sanitary conditions, not just injuries. This chart helped improve sanitation and healthcare practices, making it one of the most historically important visualizations.
Though Florence Nightingale made a very insightful chart, the objective of this project is to demonstrate that the popular coxcomb chart can be redesigned into a more interactive, scrolling-telling graphics using modernized interactive methods. 

""")



# We'll use columns to keep the image from stretching full width
col_img, col_empty = st.columns([2,1])

with col_img:
    st.markdown('<div class="image-frame">', unsafe_allow_html=True)
    st.image(
        "nightingale_original_image",
        caption=None,
        use_container_width=True
    )
    st.markdown(
        '<div class="image-caption">Florence Nightingale’s Rose Diagram.</div>',
        unsafe_allow_html=True
    )
    st.markdown('</div>', unsafe_allow_html=True)

# leave right column mostly empty for breathing room
with col_empty:
    st.write("")

# Objectives
st.markdown(" **Objective**", unsafe_allow_html=True)
st.write("""
1. To recreate and modernize Nightingale’s Coxcomb visualization using interactive tools and charts.
2. To analyze and compare monthly deaths across a two-year period.
""")

# Data Description
st.markdown(" **My Process**", unsafe_allow_html=True)
st.write("""
I analyzed and redesigned this coxcomb chart using a Jupyter notebook. I used Nightingale's Coxcomb Dataset, which contained 24 observations across 10 variables: Date, Month, Year, Army, Disease, Wounds, Others, Disease rate, Wounds rate, and other rate. I then imported the CSV file into my Jupyter notebook.
""")

st.markdown("</div>", unsafe_allow_html=True)

# --- My Analysis Section ---


st.markdown(""" **Deaths Caused by Disease - A Two-Year Monthly Comparison (1854-1856)**")

The first step in my analysis was to visualize each cause separately. I analyzed and visualized deaths caused by disease in a two-year, monthly comparison:
between April 1854 and March 1855, and between April 1855 and March 1856.
I used a polar bar chart, allowing users to hover over each month to see the exact death count from each disease.
I did this by calculating the count of deaths per month between 1854 and 1856.
""")

with open("disease_chart (2).html", "r", encoding="utf-8") as f:
    html_data = f.read()

st.components.v1.html(html_data, height=500, scrolling=False)


st.markdown("""
The chart shows that January 1855 has the highest count of deaths, with 2761 deaths counted, and June 1854 has the lowest count of fatalities between April 1854 and March 1855. Deaths from disease were at the peak during the winter months of December to February in Apr 1854-Mar 1855  and the second year, Apr 1854-Mar 1855, showed a decline in deaths, showing that the reforms made by Nightingale were very impactful.

""")


st.markdown(""" **Death Caused by Wounds sustained (Two 12-Month Coxcombs)**

I moved on to my next analysis, which compared deaths caused by wounds over two years, month by month, between April 1854 and March 1855, and between April 1855 and March 1856. I did this by calculating the monthly count of wounds sustained between 1854 and 1856. Users can hover around the chart to see the exact death count. Also, each of the wedges in the coxcomb represents the number of deaths for a given month; the larger the wedge, the higher the death count. 
""")

with open("Wound_death", "r", encoding="utf-8") as f:
    disease_chart = f.read()

st.components.v1.html(disease_chart, height=500, scrolling=True)

st.markdown("""
The first chart shows that between April 1854 and March 1855, the highest count of deaths as a result of wounds sustained was in November 1854, with 287, and August 1854 had the fewest deaths counted, with just one death.The second chart shows a bit of decline in the count of deaths between April 1855 and March 1856, with September 1855 being the highest count of deaths, with about 276 deaths and Deaths from wounds were relatively lower compared to deaths caused by disease, but there was a rise in mid-1855, which was the period of intense battle. 

""")


st.markdown(""" **Death Caused by Other Factors (Two 12-Month Coxcombs)**

I also analyzed deaths caused by other factors by calculating month-by-month counts for the periods April 1854-March 1855 and April 1855-March 1856. The pattern remains relatively consistent and low across both years
""")

with open("Others_death", "r", encoding="utf-8") as f:
    disease_chart = f.read()

st.components.v1.html(disease_chart, height=500, scrolling=True)

st.markdown("""
The first chart showed that between April 1854 and March 1855, the highest count of deaths was between January and February, with about 324 and 361 deaths, respectively. Moving onto the second chart, the wedges become smaller, showing the reduction in deaths after the health reforms and charts showed that Other causes played a minor role in the cause of death.

""")


st.markdown(""" **Average Death Rate by Cause (1854–1856)**

This bar chart shows the overall annual death rate across all causes. The interactive hover shows the exact death rates for the three causes, with a legend that identifies each cause and its color coding.  When users click on each cause in the legend, it takes out that particular cause that was clicked. It was calculated by grouping causes by rate and sorting them in descending order. For each given cause of death, annual rates were calculated per 1000 soldiers, that is, 12*1000*D (Death)/Army, then rounded to 1 decimal place. 
""")

with open("Average_rate", "r", encoding="utf-8") as f:
    disease_chart = f.read()

st.components.v1.html(disease_chart, height=500, scrolling=True)

st.markdown("""
Disease remains the highest cause of death, with an annual rate of 221, compared to other factors; others show 26.9, and wounds show 24. This indicates that Florence Nightingale was right to say that most deaths were caused by disease.
""")


st.markdown(""" **Annual Death Rate Trends by Causes**

I went on to plot a line chart to examine the trend in the death rate over the two years. Similar to the previous chart, when you go through each point, it shows the exact death rates for each month, with the legend also indicating each cause.
""")

with open("Rate_linetrend", "r", encoding="utf-8") as f:
    disease_chart = f.read()

st.components.v1.html(disease_chart, height=500, scrolling=True)

st.markdown("""
According to the line chart, there was a rise in disease-related deaths in mid-1854, followed by a drop, which then sharply increased in late 1854 through January 1855, then sharply declined through mid-1855, and then reduced further over time. Other causes were relatively low compared to diseases. 
""")


st.markdown(""" **Deaths by Other Cause- Two-Year Monthly Coxcomb Comparison (1854-1856)**

This visualization merges all causes into one parallel layout, comparing the two years. As shown, each color-coded wedge represents a cause, with the longer wedge representing the higher death count for that cause and year, and the shorter one representing the lower death count. 
""")

with open("Combined_coxcomb1", "r", encoding="utf-8") as f:
    disease_chart = f.read()

st.components.v1.html(disease_chart, height=500, scrolling=True)
st.markdown(
    "<div style='margin-top:-30px;'></div>",
    unsafe_allow_html=True
)


st.markdown("""

The first year showed higher death counts across all factors compared to the second year, which showed an overall decline in death.
""")


st.markdown(""" **Deaths by Cause- Single 12 Month Coxcomb**

This focused on a single 12-month coxcomb for a closer look at the causes of death before Florence Nightingales reforms. The hover details make it easier to identify specific months, causes, and the death count. 6.
""")

with open("Combined_coxcomb2", "r", encoding="utf-8") as f:
    disease_chart = f.read()

st.components.v1.html(disease_chart, height=730, scrolling=True)
st.markdown(
    "<div style='margin-top:-10px;'></div>",
    unsafe_allow_html=True
)


st.markdown("""
According to the chart, deaths generally spike in winter (Dec and Feb), then drop as the weather improves. The harsh weather led to harsh conditions that resulted in poor sanitation due to inadequate shelter, overcrowded tents, which created an environment where infectious diseases spread rapidly. 
""")


st.markdown(""" **Overall Discussion and Reflection**

The purpose of this project was to recreate and modernize Nightingale Coxcomb Visualization using interactive tools and charts by combining 2-year periods. I was able to provide a clearer chart, which is more engaging and easier to understand the pattern during the Crimean War.  
Across all visualizations, the fact remains that disease was an overwhelming cause of death, exceeding the battle wounds and other factors. However, there was a drastic decline in deaths during the second year after Nightingale analysis and visualization. The interactive elements, such as the hovering around and color-coded legends, allow viewers to engage more.  
This project provides clearer insights and a more modern visual that better communicates with today audience.
""")




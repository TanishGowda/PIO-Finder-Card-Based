from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from openai import OpenAI
import os
from typing import Optional
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

app = FastAPI()

# CORS middleware to allow React frontend to communicate
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

class RTIRequest(BaseModel):
    issue: str
    state: str

class RTIResponse(BaseModel):
    issue_summary: str
    central_department: Optional[dict] = None
    state_department: Optional[dict] = None
    message: Optional[str] = None

# Comprehensive department and PIO data
DEPARTMENTS_DATA = {
    # Central Departments
    "central": {
        "education": {
            "name": "Ministry of Education",
            "pio_name": "Under Secretary (RTI Cell)",
            "address": "Department of School Education and Literacy, Shastri Bhawan, New Delhi - 110001",
            "email": "us-rti@gov.in",
            "phone": "+91-11-23383936"
        },
        "health": {
            "name": "Ministry of Health and Family Welfare",
            "pio_name": "Under Secretary (RTI)",
            "address": "Nirman Bhawan, Maulana Azad Road, New Delhi - 110011",
            "email": "rti.mohfw@gov.in",
            "phone": "+91-11-23061863"
        },
        "transport": {
            "name": "Ministry of Road Transport and Highways",
            "pio_name": "Deputy Secretary (RTI Cell)",
            "address": "Transport Bhawan, 1, Parliament Street, New Delhi - 110001",
            "email": "rticell-morth@gov.in",
            "phone": "+91-11-23714018"
        },
        "railway": {
            "name": "Ministry of Railways",
            "pio_name": "Central Public Information Officer",
            "address": "Rail Bhawan, Raisina Road, New Delhi - 110001",
            "email": "cpio@rb.railnet.gov.in",
            "phone": "+91-11-23384465"
        },
        "finance": {
            "name": "Ministry of Finance",
            "pio_name": "Under Secretary (RTI Cell)",
            "address": "North Block, New Delhi - 110001",
            "email": "rti.fin@gov.in",
            "phone": "+91-11-23092453"
        },
        "police": {
            "name": "Ministry of Home Affairs",
            "pio_name": "Central Public Information Officer",
            "address": "North Block, New Delhi - 110001",
            "email": "rti-mha@nic.in",
            "phone": "+91-11-23092763"
        },
        "defense": {
            "name": "Ministry of Defence",
            "pio_name": "Under Secretary (RTI)",
            "address": "South Block, New Delhi - 110011",
            "email": "jspio2-mod@nic.in",
            "phone": "+91-11-23010097"
        },
        "agriculture": {
            "name": "Ministry of Agriculture and Farmers Welfare",
            "pio_name": "Under Secretary (RTI Cell)",
            "address": "Krishi Bhawan, New Delhi - 110001",
            "email": "rti-agricoop@gov.in",
            "phone": "+91-11-23389068"
        },
        "environment": {
            "name": "Ministry of Environment, Forest and Climate Change",
            "pio_name": "Under Secretary (RTI)",
            "address": "Indira Paryavaran Bhawan, Jor Bagh Road, New Delhi - 110003",
            "email": "rti-moef@gov.in",
            "phone": "+91-11-24695334"
        },
        "electricity": {
            "name": "Ministry of Power",
            "pio_name": "Under Secretary (RTI Cell)",
            "address": "Shram Shakti Bhawan, Rafi Marg, New Delhi - 110001",
            "email": "rti.power@gov.in",
            "phone": "+91-11-23710271"
        },
        "water": {
            "name": "Ministry of Jal Shakti",
            "pio_name": "Under Secretary (RTI)",
            "address": "Shram Shakti Bhawan, Rafi Marg, New Delhi - 110001",
            "email": "rti-mowr@gov.in",
            "phone": "+91-11-23710486"
        },
        "housing": {
            "name": "Ministry of Housing and Urban Affairs",
            "pio_name": "Under Secretary (RTI Cell)",
            "address": "Nirman Bhawan, New Delhi - 110011",
            "email": "rti-mohua@gov.in",
            "phone": "+91-11-23061681"
        },
        "labor": {
            "name": "Ministry of Labour and Employment",
            "pio_name": "Under Secretary (RTI)",
            "address": "Shram Shakti Bhawan, Rafi Marg, New Delhi - 110001",
            "email": "rti-lab@gov.in",
            "phone": "+91-11-23710108"
        },
        "telecom": {
            "name": "Ministry of Communications (Department of Telecommunications)",
            "pio_name": "Assistant Director General (RTI)",
            "address": "Sanchar Bhawan, 20 Ashoka Road, New Delhi - 110001",
            "email": "rti-dot@gov.in",
            "phone": "+91-11-23372458"
        },
        "postal": {
            "name": "Department of Posts",
            "pio_name": "Assistant Director (RTI Cell)",
            "address": "Dak Bhawan, Sansad Marg, New Delhi - 110001",
            "email": "rti-dop@gov.in",
            "phone": "+91-11-23096870"
        },
        "passport": {
            "name": "Ministry of External Affairs (Passport Services)",
            "pio_name": "Central Public Information Officer",
            "address": "Patiala House Annexe, Tilak Marg, New Delhi - 110001",
            "email": "cpio@mea.gov.in",
            "phone": "+91-11-23343179"
        },
        "foreign_affairs": {
            "name": "Ministry of External Affairs",
            "pio_name": "Central Public Information Officer",
            "address": "South Block, New Delhi - 110011",
            "email": "cpio@mea.gov.in",
            "phone": "+91-11-23343179"
        }
    },
    # State Departments - Sample data for major states
    "states": {
        "Delhi": {
            "education": {
                "name": "Directorate of Education, Delhi",
                "pio_name": "Assistant Director (RTI Cell)",
                "address": "Old Secretariat, Delhi - 110054",
                "email": "rti.doe@delhi.gov.in",
                "phone": "+91-11-23890183"
            },
            "health": {
                "name": "Delhi Health Services",
                "pio_name": "Deputy Director (RTI)",
                "address": "F-17, Karkardooma, Delhi - 110092",
                "email": "rti.health@delhi.gov.in",
                "phone": "+91-11-22370559"
            },
            "transport": {
                "name": "Delhi Transport Department",
                "pio_name": "Section Officer (RTI)",
                "address": "5/9, Under Hill Road, Delhi - 110054",
                "email": "rti.transport@delhi.gov.in",
                "phone": "+91-11-23392481"
            },
            "police": {
                "name": "Delhi Police",
                "pio_name": "ACP (RTI Cell)",
                "address": "Police Headquarters, I.P. Estate, New Delhi - 110002",
                "email": "rti-delhipolice@nic.in",
                "phone": "+91-11-23490268"
            },
            "electricity": {
                "name": "Delhi Electricity Regulatory Commission",
                "pio_name": "Secretary (RTI)",
                "address": "Viniyamak Bhawan, C-Block, Shivalik, New Delhi - 110017",
                "email": "rti@derc.gov.in",
                "phone": "+91-11-26525411"
            },
            "water": {
                "name": "Delhi Jal Board",
                "pio_name": "Executive Engineer (RTI)",
                "address": "Varunalaya Phase-II, Karol Bagh, New Delhi - 110005",
                "email": "rti@djb.gov.in",
                "phone": "+91-11-23520344"
            }
        },
        "Maharashtra": {
            "education": {
                "name": "Maharashtra Education Department",
                "pio_name": "Under Secretary (RTI)",
                "address": "Mantralaya, Mumbai - 400032",
                "email": "rti.education@maharashtra.gov.in",
                "phone": "+91-22-22026006"
            },
            "health": {
                "name": "Maharashtra Health Department",
                "pio_name": "Deputy Secretary (RTI)",
                "address": "Mantralaya, Mumbai - 400032",
                "email": "rti.health@maharashtra.gov.in",
                "phone": "+91-22-22026511"
            },
            "transport": {
                "name": "Maharashtra Transport Department",
                "pio_name": "Section Officer (RTI)",
                "address": "Mantralaya, Mumbai - 400032",
                "email": "rti.transport@maharashtra.gov.in",
                "phone": "+91-22-22027956"
            },
            "police": {
                "name": "Maharashtra Police",
                "pio_name": "DCP (RTI Cell)",
                "address": "Police Headquarters, Mumbai - 400001",
                "email": "rti-mahapolice@gov.in",
                "phone": "+91-22-22621855"
            }
        },
        "Karnataka": {
            "education": {
                "name": "Karnataka Education Department",
                "pio_name": "Under Secretary (RTI)",
                "address": "M.S. Building, Dr. Ambedkar Road, Bangalore - 560001",
                "email": "rti.education@karnataka.gov.in",
                "phone": "+91-80-22253503"
            },
            "health": {
                "name": "Karnataka Health Department",
                "pio_name": "Deputy Secretary (RTI)",
                "address": "Arogya Soudha, Magadi Road, Bangalore - 560023",
                "email": "rti.health@karnataka.gov.in",
                "phone": "+91-80-22350511"
            },
            "transport": {
                "name": "Karnataka Transport Department",
                "pio_name": "Section Officer (RTI)",
                "address": "Parivahana Soudha, Bangalore - 560009",
                "email": "rti.transport@karnataka.gov.in",
                "phone": "+91-80-22868390"
            }
        },
        "Tamil Nadu": {
            "education": {
                "name": "Tamil Nadu Education Department",
                "pio_name": "Deputy Secretary (RTI)",
                "address": "Fort St. George, Chennai - 600009",
                "email": "rti.education@tn.gov.in",
                "phone": "+91-44-25670123"
            },
            "health": {
                "name": "Tamil Nadu Health Department",
                "pio_name": "Deputy Secretary (RTI)",
                "address": "DMS Campus, Teynampet, Chennai - 600006",
                "email": "rti.health@tn.gov.in",
                "phone": "+91-44-24321234"
            },
            "transport": {
                "name": "Tamil Nadu Transport Department",
                "pio_name": "Assistant Commissioner (RTI)",
                "address": "Ezhilagam, Chepauk, Chennai - 600005",
                "email": "rti.transport@tn.gov.in",
                "phone": "+91-44-24351324"
            }
        },
        "West Bengal": {
            "education": {
                "name": "West Bengal Education Department",
                "pio_name": "Deputy Secretary (RTI)",
                "address": "Bikash Bhawan, Salt Lake, Kolkata - 700091",
                "email": "rti.education@wb.gov.in",
                "phone": "+91-33-23341031"
            },
            "health": {
                "name": "West Bengal Health Department",
                "pio_name": "Deputy Secretary (RTI)",
                "address": "Swasthya Bhawan, Salt Lake, Kolkata - 700091",
                "email": "rti.health@wb.gov.in",
                "phone": "+91-33-23575900"
            },
            "transport": {
                "name": "West Bengal Transport Department",
                "pio_name": "Section Officer (RTI)",
                "address": "Paribahan Bhawan, Kolkata - 700001",
                "email": "rti.transport@wb.gov.in",
                "phone": "+91-33-22143526"
            }
        }
    }
}

def get_rti_info_from_openai(issue: str, state: str) -> dict:
    """Use OpenAI to analyze the issue and provide department and PIO details"""
    
    system_prompt = f"""You are an RTI (Right to Information) assistant for India. Your job is to help users identify which government department they should send their RTI application to, along with the Public Information Officer (PIO) contact details.

User's State: {state}
User's Issue: {{issue}}

IMPORTANT RULES:
1. If the user asks general questions, greetings, or anything NOT related to filing an RTI (like "hello", "how are you", "what is RTI", etc.), respond with ONLY:
   {{"out_of_scope": true}}

2. For valid RTI-related queries, provide complete information in this JSON format:
   {{
     "out_of_scope": false,
     "issue_summary": "Brief 1-2 sentence summary of the user's issue",
     "central_department": {{
       "name": "Full official name of the central ministry/department",
       "pio_name": "Public Information Officer designation",
       "address": "Complete postal address with pincode"
     }} or null if no central department handles this,
     "state_department": {{
       "name": "Full official name of the state department",
       "pio_name": "Public Information Officer designation",
       "address": "Complete postal address with pincode"
     }} or null if no state department handles this
   }}

3. ALWAYS evaluate BOTH central and state options:
   - If ONLY state level handles it (schools, state police, local transport, state electricity): central_department = null
   - If ONLY central level handles it (railways, defense, income tax): state_department = null
   - If BOTH levels can handle it: provide both
   - For PASSPORTS: 
     * state_department = Regional Passport Office in user's state (this is where they should file RTI)
     * central_department = Ministry of External Affairs headquarters in New Delhi (only if no regional office exists)

4. Provide accurate department names and COMPLETE postal addresses. Addresses must include:
   - Building name/number
   - Street/Road name
   - Area/Locality
   - City name
   - State name
   - PIN code (6 digits)

5. For state departments, provide details specific to the user's state: {state}

6. Do NOT include email or phone numbers in the response. Only provide name, PIO name, and complete postal address.

7. Sometimes the user might give an RTI draft as input. Understand the issue from this draft and give the correct PIO details.

Examples:
- "Hello" → {{"out_of_scope": true}}
- "My passport is delayed" (Karnataka) → state_department: Regional Passport Office Bengaluru with COMPLETE address, central_department: Ministry of External Affairs New Delhi
- "School funding in Karnataka" → central_department: null, state_department: Karnataka Education Department with COMPLETE address
- "Railway ticket refund" → central_department: Ministry of Railways New Delhi with COMPLETE address, state_department: null
- "Electricity connection in Delhi" → central_department: null, state_department: Delhi Electricity Department with COMPLETE address
"""

    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"State: {state}\nIssue: {issue}"}
            ],
            response_format={"type": "json_object"},
            temperature=0.2
        )
        
        result = response.choices[0].message.content
        import json
        return json.loads(result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"OpenAI API error: {str(e)}")

def get_departments_for_categories(categories: list, state: str, level: str) -> list:
    """Get department information based on categories, state, and level"""
    departments = []
    
    for category in categories:
        # Add state department if applicable
        if level in ["state", "both"]:
            if state in DEPARTMENTS_DATA["states"] and category in DEPARTMENTS_DATA["states"][state]:
                dept_info = DEPARTMENTS_DATA["states"][state][category].copy()
                dept_info["type"] = "State Department"
                dept_info["state"] = state
                departments.append(dept_info)
        
        # Add central department if applicable
        if level in ["central", "both"] or (level == "state" and state not in DEPARTMENTS_DATA["states"]):
            if category in DEPARTMENTS_DATA["central"]:
                dept_info = DEPARTMENTS_DATA["central"][category].copy()
                dept_info["type"] = "Central Ministry/Department"
                dept_info["state"] = "Central"
                departments.append(dept_info)
    
    return departments

@app.post("/api/analyze-issue", response_model=RTIResponse)
async def analyze_issue(request: RTIRequest):
    """Analyze the user's issue and return appropriate department information"""
    
    if not request.issue or not request.state:
        raise HTTPException(status_code=400, detail="Issue and state are required")
    
    # Get complete response from OpenAI
    ai_response = get_rti_info_from_openai(request.issue, request.state)
    
    # Check if out of scope
    if ai_response.get("out_of_scope", False):
        return RTIResponse(
            issue_summary="",
            central_department=None,
            state_department=None,
            message="I am only designed to understand your issue and give the PIO details."
        )
    
    # Return the OpenAI response directly
    return RTIResponse(
        issue_summary=ai_response.get("issue_summary", ""),
        central_department=ai_response.get("central_department"),
        state_department=ai_response.get("state_department")
    )

@app.get("/api/states")
async def get_states():
    """Return list of Indian states and union territories"""
    states = [
        "Andhra Pradesh", "Arunachal Pradesh", "Assam", "Bihar", "Chhattisgarh",
        "Goa", "Gujarat", "Haryana", "Himachal Pradesh", "Jharkhand", "Karnataka",
        "Kerala", "Madhya Pradesh", "Maharashtra", "Manipur", "Meghalaya", "Mizoram",
        "Nagaland", "Odisha", "Punjab", "Rajasthan", "Sikkim", "Tamil Nadu",
        "Telangana", "Tripura", "Uttar Pradesh", "Uttarakhand", "West Bengal",
        "Andaman and Nicobar Islands", "Chandigarh", "Dadra and Nagar Haveli and Daman and Diu",
        "Delhi", "Jammu and Kashmir", "Ladakh", "Lakshadweep", "Puducherry"
    ]
    return {"states": sorted(states)}

@app.get("/")
async def root():
    return {"message": "RTI Department Finder API is running"}


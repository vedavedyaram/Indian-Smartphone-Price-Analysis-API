
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import pandas as pd
import os

# Create FastAPI application
app = FastAPI(
    title="Indian Smartphone Price Analysis API",
    description="API to manage and analyze Indian smartphone data",
    version="1.0"
)

# CSV file path
file = "Indian_Smartphone_Price_Analysis_Cleaned.csv"

# Load CSV file
if not os.path.exists(file):
    raise FileNotFoundError(f"CSV file not found: {file}")

df = pd.read_csv(file)

# Required columns
required_columns = [
    "Brand", "Model", "RAM", "Color", "Storage",
    "Price", "Display", "Processor", "Warranty", "Battery"
]

# Check required columns
missing_columns = [
    col for col in required_columns if col not in df.columns
]

if missing_columns:
    raise ValueError(f"Missing CSV columns: {missing_columns}")

# Convert Price into numeric datatype
df["Price"] = pd.to_numeric(df["Price"], errors="coerce")


# Pydantic Model with Validation
class SmartphoneData(BaseModel):

    Brand: str = Field(min_length=1)
    Model: str = Field(min_length=1)
    RAM: str = Field(min_length=1)
    Color: str = Field(min_length=1)
    Storage: str = Field(min_length=1)

    Price: float = Field(gt=0)

    Display: str = Field(min_length=1)
    Processor: str = Field(min_length=1)
    Warranty: str = Field(min_length=1)
    Battery: str = Field(min_length=1)


# Helper function to save CSV
def save_data():

    try:
        df.to_csv(file, index=False)
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Unable to save CSV file: {str(e)}"
        )


# 1. Home API
@app.get("/")
def home():

    return {
        "message": "Welcome to Indian Smartphone Price Analysis API"
    }


# 2. Get all smartphones
@app.get("/mobiles")
def get_mobiles():

    return df.to_dict(orient="records")


# 3. Search smartphones by brand
@app.get("/mobiles/brand")
def search_brand(brand: str):

    if not brand.strip():
        raise HTTPException(
            status_code=400,
            detail="Brand cannot be empty"
        )

    result = df[
        df["Brand"].str.contains(
            brand, case=False, na=False, regex=False
        )
    ]

    return result.to_dict(orient="records")


# 4. Search smartphones by model
@app.get("/mobiles/model")
def search_model(model: str):

    if not model.strip():
        raise HTTPException(
            status_code=400,
            detail="Model cannot be empty"
        )

    result = df[
        df["Model"].str.contains(
            model, case=False, na=False, regex=False
        )
    ]

    return result.to_dict(orient="records")


# 5. Filter smartphones by price
@app.get("/mobiles/price")
def filter_price(min_price: float, max_price: float):

    if min_price <= 0 or max_price <= 0:
        raise HTTPException(
            status_code=400,
            detail="Price must be greater than zero"
        )

    if min_price > max_price:
        raise HTTPException(
            status_code=400,
            detail="Minimum price cannot be greater than maximum price"
        )

    result = df[
        (df["Price"] >= min_price) &
        (df["Price"] <= max_price)
    ]

    return result.to_dict(orient="records")


# 6. Filter smartphones by RAM
@app.get("/mobiles/ram")
def filter_ram(ram: str):

    if not ram.strip():
        raise HTTPException(
            status_code=400,
            detail="RAM cannot be empty"
        )

    result = df[
        df["RAM"].str.contains(
            ram, case=False, na=False, regex=False
        )
    ]

    return result.to_dict(orient="records")


# 7. Filter smartphones by storage
@app.get("/mobiles/storage")
def filter_storage(storage: str):

    if not storage.strip():
        raise HTTPException(
            status_code=400,
            detail="Storage cannot be empty"
        )

    result = df[
        df["Storage"].str.contains(
            storage, case=False, na=False, regex=False
        )
    ]

    return result.to_dict(orient="records")


# 8. Add smartphone - POST
@app.post("/mobiles")
def add_smartphone(mobile: SmartphoneData):

    global df

    new_mobile = pd.DataFrame(
        [mobile.model_dump()]
    )

    old_df = df.copy()

    try:
        df = pd.concat(
            [df, new_mobile],
            ignore_index=True
        )

        save_data()

        return {
            "message": "Smartphone added successfully",
            "smartphone": mobile.model_dump()
        }

    except Exception as e:

        df = old_df

        if isinstance(e, HTTPException):
            raise e

        raise HTTPException(
            status_code=500,
            detail=f"Unable to add smartphone: {str(e)}"
        )


# 9. Update smartphone - PUT
@app.put("/mobiles/{mobile_id}")
def update_smartphone(
    mobile_id: int,
    mobile: SmartphoneData
):

    global df

    if mobile_id < 0 or mobile_id >= len(df):
        raise HTTPException(
            status_code=404,
            detail="Smartphone not found"
        )

    old_df = df.copy()

    try:
        df.loc[mobile_id] = mobile.model_dump()

        save_data()

        return {
            "message": "Smartphone updated successfully",
            "mobile_id": mobile_id,
            "smartphone": mobile.model_dump()
        }

    except Exception as e:

        df = old_df

        if isinstance(e, HTTPException):
            raise e

        raise HTTPException(
            status_code=500,
            detail=f"Unable to update smartphone: {str(e)}"
        )


# 10. Delete smartphone - DELETE
@app.delete("/mobiles/{mobile_id}")
def delete_smartphone(mobile_id: int):

    global df

    if mobile_id < 0 or mobile_id >= len(df):
        raise HTTPException(
            status_code=404,
            detail="Smartphone not found"
        )

    old_df = df.copy()

    try:
        deleted_mobile = df.iloc[mobile_id].to_dict()

        df = df.drop(
            index=mobile_id
        ).reset_index(drop=True)

        save_data()

        return {
            "message": "Smartphone deleted successfully",
            "deleted_smartphone": deleted_mobile
        }

    except Exception as e:

        df = old_df

        if isinstance(e, HTTPException):
            raise e

        raise HTTPException(
            status_code=500,
            detail=f"Unable to delete smartphone: {str(e)}"
        )

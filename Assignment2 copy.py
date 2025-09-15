{
 "cells": [
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "# Assignment 2\n",
    "\n",
    "**Student Name**: Oak Soe Kyaw\n",
    "\n",
    "**Student ID**: ST125064\n"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "# Importing Libraries\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 45,
   "metadata": {},
   "outputs": [],
   "source": [
    "import numpy as np\n",
    "import pandas as pd\n",
    "import seaborn as sns\n",
    "import matplotlib.pyplot as plt \n",
    "import warnings\n",
    "\n",
    "\n",
    "warnings.filterwarnings('ignore')"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "# Loading Dataset\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 46,
   "metadata": {},
   "outputs": [],
   "source": [
    "df = pd.read_csv('./data/Predicting Car Prices.csv')"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 47,
   "metadata": {},
   "outputs": [
    {
     "data": {
      "application/vnd.microsoft.datawrangler.viewer.v0+json": {
       "columns": [
        {
         "name": "index",
         "rawType": "int64",
         "type": "integer"
        },
        {
         "name": "name",
         "rawType": "object",
         "type": "string"
        },
        {
         "name": "year",
         "rawType": "int64",
         "type": "integer"
        },
        {
         "name": "selling_price",
         "rawType": "int64",
         "type": "integer"
        },
        {
         "name": "km_driven",
         "rawType": "int64",
         "type": "integer"
        },
        {
         "name": "fuel",
         "rawType": "object",
         "type": "string"
        },
        {
         "name": "seller_type",
         "rawType": "object",
         "type": "string"
        },
        {
         "name": "transmission",
         "rawType": "object",
         "type": "string"
        },
        {
         "name": "owner",
         "rawType": "object",
         "type": "string"
        },
        {
         "name": "mileage",
         "rawType": "object",
         "type": "string"
        },
        {
         "name": "engine",
         "rawType": "object",
         "type": "string"
        },
        {
         "name": "max_power",
         "rawType": "object",
         "type": "string"
        },
        {
         "name": "torque",
         "rawType": "object",
         "type": "string"
        },
        {
         "name": "seats",
         "rawType": "float64",
         "type": "float"
        }
       ],
       "conversionMethod": "pd.DataFrame",
       "ref": "f632c699-1585-4d79-8faa-b41088ab89d5",
       "rows": [
        [
         "0",
         "Maruti Swift Dzire VDI",
         "2014",
         "450000",
         "145500",
         "Diesel",
         "Individual",
         "Manual",
         "First Owner",
         "23.4 kmpl",
         "1248 CC",
         "74 bhp",
         "190Nm@ 2000rpm",
         "5.0"
        ],
        [
         "1",
         "Skoda Rapid 1.5 TDI Ambition",
         "2014",
         "370000",
         "120000",
         "Diesel",
         "Individual",
         "Manual",
         "Second Owner",
         "21.14 kmpl",
         "1498 CC",
         "103.52 bhp",
         "250Nm@ 1500-2500rpm",
         "5.0"
        ],
        [
         "2",
         "Honda City 2017-2020 EXi",
         "2006",
         "158000",
         "140000",
         "Petrol",
         "Individual",
         "Manual",
         "Third Owner",
         "17.7 kmpl",
         "1497 CC",
         "78 bhp",
         "12.7@ 2,700(kgm@ rpm)",
         "5.0"
        ],
        [
         "3",
         "Hyundai i20 Sportz Diesel",
         "2010",
         "225000",
         "127000",
         "Diesel",
         "Individual",
         "Manual",
         "First Owner",
         "23.0 kmpl",
         "1396 CC",
         "90 bhp",
         "22.4 kgm at 1750-2750rpm",
         "5.0"
        ],
        [
         "4",
         "Maruti Swift VXI BSIII",
         "2007",
         "130000",
         "120000",
         "Petrol",
         "Individual",
         "Manual",
         "First Owner",
         "16.1 kmpl",
         "1298 CC",
         "88.2 bhp",
         "11.5@ 4,500(kgm@ rpm)",
         "5.0"
        ]
       ],
       "shape": {
        "columns": 13,
        "rows": 5
       }
      },
      "text/html": [
       "<div>\n",
       "<style scoped>\n",
       "    .dataframe tbody tr th:only-of-type {\n",
       "        vertical-align: middle;\n",
       "    }\n",
       "\n",
       "    .dataframe tbody tr th {\n",
       "        vertical-align: top;\n",
       "    }\n",
       "\n",
       "    .dataframe thead th {\n",
       "        text-align: right;\n",
       "    }\n",
       "</style>\n",
       "<table border=\"1\" class=\"dataframe\">\n",
       "  <thead>\n",
       "    <tr style=\"text-align: right;\">\n",
       "      <th></th>\n",
       "      <th>name</th>\n",
       "      <th>year</th>\n",
       "      <th>selling_price</th>\n",
       "      <th>km_driven</th>\n",
       "      <th>fuel</th>\n",
       "      <th>seller_type</th>\n",
       "      <th>transmission</th>\n",
       "      <th>owner</th>\n",
       "      <th>mileage</th>\n",
       "      <th>engine</th>\n",
       "      <th>max_power</th>\n",
       "      <th>torque</th>\n",
       "      <th>seats</th>\n",
       "    </tr>\n",
       "  </thead>\n",
       "  <tbody>\n",
       "    <tr>\n",
       "      <th>0</th>\n",
       "      <td>Maruti Swift Dzire VDI</td>\n",
       "      <td>2014</td>\n",
       "      <td>450000</td>\n",
       "      <td>145500</td>\n",
       "      <td>Diesel</td>\n",
       "      <td>Individual</td>\n",
       "      <td>Manual</td>\n",
       "      <td>First Owner</td>\n",
       "      <td>23.4 kmpl</td>\n",
       "      <td>1248 CC</td>\n",
       "      <td>74 bhp</td>\n",
       "      <td>190Nm@ 2000rpm</td>\n",
       "      <td>5.0</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>1</th>\n",
       "      <td>Skoda Rapid 1.5 TDI Ambition</td>\n",
       "      <td>2014</td>\n",
       "      <td>370000</td>\n",
       "      <td>120000</td>\n",
       "      <td>Diesel</td>\n",
       "      <td>Individual</td>\n",
       "      <td>Manual</td>\n",
       "      <td>Second Owner</td>\n",
       "      <td>21.14 kmpl</td>\n",
       "      <td>1498 CC</td>\n",
       "      <td>103.52 bhp</td>\n",
       "      <td>250Nm@ 1500-2500rpm</td>\n",
       "      <td>5.0</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>2</th>\n",
       "      <td>Honda City 2017-2020 EXi</td>\n",
       "      <td>2006</td>\n",
       "      <td>158000</td>\n",
       "      <td>140000</td>\n",
       "      <td>Petrol</td>\n",
       "      <td>Individual</td>\n",
       "      <td>Manual</td>\n",
       "      <td>Third Owner</td>\n",
       "      <td>17.7 kmpl</td>\n",
       "      <td>1497 CC</td>\n",
       "      <td>78 bhp</td>\n",
       "      <td>12.7@ 2,700(kgm@ rpm)</td>\n",
       "      <td>5.0</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>3</th>\n",
       "      <td>Hyundai i20 Sportz Diesel</td>\n",
       "      <td>2010</td>\n",
       "      <td>225000</td>\n",
       "      <td>127000</td>\n",
       "      <td>Diesel</td>\n",
       "      <td>Individual</td>\n",
       "      <td>Manual</td>\n",
       "      <td>First Owner</td>\n",
       "      <td>23.0 kmpl</td>\n",
       "      <td>1396 CC</td>\n",
       "      <td>90 bhp</td>\n",
       "      <td>22.4 kgm at 1750-2750rpm</td>\n",
       "      <td>5.0</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>4</th>\n",
       "      <td>Maruti Swift VXI BSIII</td>\n",
       "      <td>2007</td>\n",
       "      <td>130000</td>\n",
       "      <td>120000</td>\n",
       "      <td>Petrol</td>\n",
       "      <td>Individual</td>\n",
       "      <td>Manual</td>\n",
       "      <td>First Owner</td>\n",
       "      <td>16.1 kmpl</td>\n",
       "      <td>1298 CC</td>\n",
       "      <td>88.2 bhp</td>\n",
       "      <td>11.5@ 4,500(kgm@ rpm)</td>\n",
       "      <td>5.0</td>\n",
       "    </tr>\n",
       "  </tbody>\n",
       "</table>\n",
       "</div>"
      ],
      "text/plain": [
       "                           name  year  selling_price  km_driven    fuel  \\\n",
       "0        Maruti Swift Dzire VDI  2014         450000     145500  Diesel   \n",
       "1  Skoda Rapid 1.5 TDI Ambition  2014         370000     120000  Diesel   \n",
       "2      Honda City 2017-2020 EXi  2006         158000     140000  Petrol   \n",
       "3     Hyundai i20 Sportz Diesel  2010         225000     127000  Diesel   \n",
       "4        Maruti Swift VXI BSIII  2007         130000     120000  Petrol   \n",
       "\n",
       "  seller_type transmission         owner     mileage   engine   max_power  \\\n",
       "0  Individual       Manual   First Owner   23.4 kmpl  1248 CC      74 bhp   \n",
       "1  Individual       Manual  Second Owner  21.14 kmpl  1498 CC  103.52 bhp   \n",
       "2  Individual       Manual   Third Owner   17.7 kmpl  1497 CC      78 bhp   \n",
       "3  Individual       Manual   First Owner   23.0 kmpl  1396 CC      90 bhp   \n",
       "4  Individual       Manual   First Owner   16.1 kmpl  1298 CC    88.2 bhp   \n",
       "\n",
       "                     torque  seats  \n",
       "0            190Nm@ 2000rpm    5.0  \n",
       "1       250Nm@ 1500-2500rpm    5.0  \n",
       "2     12.7@ 2,700(kgm@ rpm)    5.0  \n",
       "3  22.4 kgm at 1750-2750rpm    5.0  \n",
       "4     11.5@ 4,500(kgm@ rpm)    5.0  "
      ]
     },
     "execution_count": 47,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "df.head()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 48,
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "(8128, 13)"
      ]
     },
     "execution_count": 48,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "df.shape"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 49,
   "metadata": {},
   "outputs": [
    {
     "data": {
      "application/vnd.microsoft.datawrangler.viewer.v0+json": {
       "columns": [
        {
         "name": "index",
         "rawType": "object",
         "type": "string"
        },
        {
         "name": "year",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "selling_price",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "km_driven",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "seats",
         "rawType": "float64",
         "type": "float"
        }
       ],
       "conversionMethod": "pd.DataFrame",
       "ref": "1a9498d6-430d-4257-9f26-ee31b013715b",
       "rows": [
        [
         "count",
         "8128.0",
         "8128.0",
         "8128.0",
         "7907.0"
        ],
        [
         "mean",
         "2013.8040108267717",
         "638271.8077017716",
         "69819.51082677166",
         "5.41671936259011"
        ],
        [
         "std",
         "4.044248753683614",
         "806253.4035082327",
         "56550.554958218585",
         "0.95958752023394"
        ],
        [
         "min",
         "1983.0",
         "29999.0",
         "1.0",
         "2.0"
        ],
        [
         "25%",
         "2011.0",
         "254999.0",
         "35000.0",
         "5.0"
        ],
        [
         "50%",
         "2015.0",
         "450000.0",
         "60000.0",
         "5.0"
        ],
        [
         "75%",
         "2017.0",
         "675000.0",
         "98000.0",
         "5.0"
        ],
        [
         "max",
         "2020.0",
         "10000000.0",
         "2360457.0",
         "14.0"
        ]
       ],
       "shape": {
        "columns": 4,
        "rows": 8
       }
      },
      "text/html": [
       "<div>\n",
       "<style scoped>\n",
       "    .dataframe tbody tr th:only-of-type {\n",
       "        vertical-align: middle;\n",
       "    }\n",
       "\n",
       "    .dataframe tbody tr th {\n",
       "        vertical-align: top;\n",
       "    }\n",
       "\n",
       "    .dataframe thead th {\n",
       "        text-align: right;\n",
       "    }\n",
       "</style>\n",
       "<table border=\"1\" class=\"dataframe\">\n",
       "  <thead>\n",
       "    <tr style=\"text-align: right;\">\n",
       "      <th></th>\n",
       "      <th>year</th>\n",
       "      <th>selling_price</th>\n",
       "      <th>km_driven</th>\n",
       "      <th>seats</th>\n",
       "    </tr>\n",
       "  </thead>\n",
       "  <tbody>\n",
       "    <tr>\n",
       "      <th>count</th>\n",
       "      <td>8128.000000</td>\n",
       "      <td>8.128000e+03</td>\n",
       "      <td>8.128000e+03</td>\n",
       "      <td>7907.000000</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>mean</th>\n",
       "      <td>2013.804011</td>\n",
       "      <td>6.382718e+05</td>\n",
       "      <td>6.981951e+04</td>\n",
       "      <td>5.416719</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>std</th>\n",
       "      <td>4.044249</td>\n",
       "      <td>8.062534e+05</td>\n",
       "      <td>5.655055e+04</td>\n",
       "      <td>0.959588</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>min</th>\n",
       "      <td>1983.000000</td>\n",
       "      <td>2.999900e+04</td>\n",
       "      <td>1.000000e+00</td>\n",
       "      <td>2.000000</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>25%</th>\n",
       "      <td>2011.000000</td>\n",
       "      <td>2.549990e+05</td>\n",
       "      <td>3.500000e+04</td>\n",
       "      <td>5.000000</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>50%</th>\n",
       "      <td>2015.000000</td>\n",
       "      <td>4.500000e+05</td>\n",
       "      <td>6.000000e+04</td>\n",
       "      <td>5.000000</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>75%</th>\n",
       "      <td>2017.000000</td>\n",
       "      <td>6.750000e+05</td>\n",
       "      <td>9.800000e+04</td>\n",
       "      <td>5.000000</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>max</th>\n",
       "      <td>2020.000000</td>\n",
       "      <td>1.000000e+07</td>\n",
       "      <td>2.360457e+06</td>\n",
       "      <td>14.000000</td>\n",
       "    </tr>\n",
       "  </tbody>\n",
       "</table>\n",
       "</div>"
      ],
      "text/plain": [
       "              year  selling_price     km_driven        seats\n",
       "count  8128.000000   8.128000e+03  8.128000e+03  7907.000000\n",
       "mean   2013.804011   6.382718e+05  6.981951e+04     5.416719\n",
       "std       4.044249   8.062534e+05  5.655055e+04     0.959588\n",
       "min    1983.000000   2.999900e+04  1.000000e+00     2.000000\n",
       "25%    2011.000000   2.549990e+05  3.500000e+04     5.000000\n",
       "50%    2015.000000   4.500000e+05  6.000000e+04     5.000000\n",
       "75%    2017.000000   6.750000e+05  9.800000e+04     5.000000\n",
       "max    2020.000000   1.000000e+07  2.360457e+06    14.000000"
      ]
     },
     "execution_count": 49,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "df.describe()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 50,
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "<class 'pandas.core.frame.DataFrame'>\n",
      "RangeIndex: 8128 entries, 0 to 8127\n",
      "Data columns (total 13 columns):\n",
      " #   Column         Non-Null Count  Dtype  \n",
      "---  ------         --------------  -----  \n",
      " 0   name           8128 non-null   object \n",
      " 1   year           8128 non-null   int64  \n",
      " 2   selling_price  8128 non-null   int64  \n",
      " 3   km_driven      8128 non-null   int64  \n",
      " 4   fuel           8128 non-null   object \n",
      " 5   seller_type    8128 non-null   object \n",
      " 6   transmission   8128 non-null   object \n",
      " 7   owner          8128 non-null   object \n",
      " 8   mileage        7907 non-null   object \n",
      " 9   engine         7907 non-null   object \n",
      " 10  max_power      7913 non-null   object \n",
      " 11  torque         7906 non-null   object \n",
      " 12  seats          7907 non-null   float64\n",
      "dtypes: float64(1), int64(3), object(9)\n",
      "memory usage: 825.6+ KB\n"
     ]
    }
   ],
   "source": [
    "df.info()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 51,
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "Index(['name', 'year', 'selling_price', 'km_driven', 'fuel', 'seller_type',\n",
       "       'transmission', 'owner', 'mileage', 'engine', 'max_power', 'torque',\n",
       "       'seats'],\n",
       "      dtype='object')"
      ]
     },
     "execution_count": 51,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "df.columns"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "# Data Set Cleaning\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 52,
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "array(['First Owner', 'Second Owner', 'Third Owner',\n",
       "       'Fourth & Above Owner', 'Test Drive Car'], dtype=object)"
      ]
     },
     "execution_count": 52,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "df['owner'].unique()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "For the feature owner, map First owner to 1, ..., Test Drive Car to 5\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 53,
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "array([1, 2, 3, 4, 5])"
      ]
     },
     "execution_count": 53,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "#mapping the owner column\n",
    "owner_map={\n",
    "    'First Owner': 1,\n",
    "    'Second Owner': 2,\n",
    "    'Third Owner': 3,\n",
    "    'Fourth & Above Owner': 4,\n",
    "    'Test Drive Car': 5,\n",
    "}\n",
    "\n",
    "df['owner'] = df['owner'].map(owner_map)\n",
    "df[\"owner\"].unique()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "For the feature fuel, remove all rows with CNG and LPG because CNG and LPG use a different\n",
    "mileage system i.e., km/kg which is different from kmfeaturepl for Diesel and Petrol\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 54,
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "array(['Diesel', 'Petrol', 'LPG', 'CNG'], dtype=object)"
      ]
     },
     "execution_count": 54,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "df['fuel'].unique()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 55,
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "array(['Manual', 'Automatic'], dtype=object)"
      ]
     },
     "execution_count": 55,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "df['transmission'].unique()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 56,
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "array(['Diesel', 'Petrol'], dtype=object)"
      ]
     },
     "execution_count": 56,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "#removing rows of fuel with CNG LPG\n",
    "df = df[~df['fuel'].isin(['CNG', 'LPG'])]\n",
    "df['fuel'].unique()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "For the feature mileage, remove “kmpl” and convert the column to numerical type (e.g., float).\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 57,
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "0     23.4 kmpl\n",
      "1    21.14 kmpl\n",
      "2     17.7 kmpl\n",
      "3     23.0 kmpl\n",
      "4     16.1 kmpl\n",
      "Name: mileage, dtype: object\n"
     ]
    }
   ],
   "source": [
    "print(df['mileage'].head())"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 58,
   "metadata": {},
   "outputs": [],
   "source": [
    "df['mileage'] = df['mileage'].str.split(' ').str[0].astype(float)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 59,
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "0    23.40\n",
      "1    21.14\n",
      "2    17.70\n",
      "3    23.00\n",
      "4    16.10\n",
      "Name: mileage, dtype: float64\n"
     ]
    }
   ],
   "source": [
    "print(df['mileage'].head())"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "For the feature engine, remove “CC” and convert the column to numerical type (e.g., float)\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 60,
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "array([1248., 1498., 1497., 1396., 1298., 1197.,  796., 1364., 1399.,\n",
       "       1461.,  993.,   nan, 1061., 1198., 1199.,  998., 1591., 2179.,\n",
       "       1368., 2982., 2494., 2143., 2477., 1462., 2755., 1968., 1798.,\n",
       "       1196., 1373., 1598., 1998., 1086., 1194., 1172., 1405., 1582.,\n",
       "        999., 2487., 1999., 3604., 2987., 1995., 1451., 1969., 2967.,\n",
       "       2497., 1797., 1991., 2362., 1493., 1599., 1341., 1794.,  799.,\n",
       "       1193., 2696., 1495., 1186., 1047., 2498., 2956., 2523., 1120.,\n",
       "        624., 1496., 1984., 2354.,  814.,  793., 1799.,  936., 1956.,\n",
       "       1997., 1499., 1948., 2997., 2489., 2499., 2609., 2953., 1150.,\n",
       "       1994., 1388., 1527., 2199.,  995., 2993., 1586., 1390.,  909.,\n",
       "       2393., 3198., 1339., 2835., 2092., 1595., 2496., 1596., 1597.,\n",
       "       2596., 2148., 1299., 1590., 2231., 2694., 2200., 1795., 1896.,\n",
       "       1796., 1422., 1489., 2359., 2197., 2999., 1781., 2650., 1343.,\n",
       "       2446., 3498., 2198., 2776., 1950.])"
      ]
     },
     "execution_count": 60,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "df['engine'] = df['engine'].str.replace(' CC', '').astype(float)\n",
    "df['engine'].unique()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "Do the same for Max_Power.\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 61,
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "array([ 74.   , 103.52 ,  78.   ,  90.   ,  88.2  ,  81.86 ,  37.   ,\n",
       "        67.1  ,  68.1  , 108.45 ,  60.   ,  73.9  ,     nan,  67.   ,\n",
       "        82.   ,  88.5  ,  46.3  ,  88.73 ,  64.1  ,  98.6  ,  88.8  ,\n",
       "        83.81 ,  83.1  ,  47.3  ,  73.8  ,  34.2  ,  35.   ,  81.83 ,\n",
       "       121.3  , 138.03 , 160.77 , 117.3  , 116.3  ,  83.14 ,  67.05 ,\n",
       "       168.5  , 100.   , 120.7  ,  98.63 , 175.56 , 103.25 , 171.5  ,\n",
       "       100.6  , 174.33 , 187.74 , 170.   ,  78.9  ,  88.76 ,  86.8  ,\n",
       "       108.495, 108.62 ,  93.7  , 103.6  ,  98.59 , 189.   ,  67.04 ,\n",
       "        68.05 ,  82.85 ,  81.8  ,  73.   , 120.   ,  94.68 , 160.   ,\n",
       "        65.   , 155.   ,  69.01 , 126.32 , 138.1  ,  83.8  , 126.2  ,\n",
       "        98.96 ,  62.1  ,  86.7  , 188.   , 214.56 , 177.   , 280.   ,\n",
       "       148.31 , 254.79 , 190.   , 177.46 , 204.   , 141.   , 117.6  ,\n",
       "       241.4  , 282.   , 150.   , 147.5  , 108.5  , 103.5  , 183.   ,\n",
       "       181.04 , 157.7  , 164.7  ,  91.1  , 400.   ,  68.   ,  75.   ,\n",
       "        85.8  ,  87.2  ,  53.   , 118.   , 103.2  ,  83.   ,  84.   ,\n",
       "       147.94 ,  74.02 ,  53.3  ,  80.   ,  88.7  ,  97.7  , 121.36 ,\n",
       "       162.   , 140.   ,  94.   , 100.57 ,  82.9  ,  83.11 ,  70.   ,\n",
       "       153.86 , 121.   , 126.3  ,  73.97 , 171.   ,  69.   ,  99.6  ,\n",
       "       102.   , 105.   ,  63.   ,  79.4  ,  97.9  ,  63.1  ,  66.1  ,\n",
       "       110.   , 174.5  ,  53.26 ,  73.75 ,  67.06 ,  64.08 ,  37.5  ,\n",
       "       189.3  , 158.8  ,  55.2  ,  71.01 ,  73.74 , 147.9  ,  71.   ,\n",
       "        77.   , 121.4  , 113.4  ,  47.   , 130.   ,  57.6  , 138.   ,\n",
       "        52.8  ,  53.64 ,  53.5  ,  76.8  ,  82.4  , 113.42 ,  76.   ,\n",
       "        84.8  ,   0.   ,  56.3  , 218.   , 112.   ,  92.   , 105.5  ,\n",
       "       169.   ,  95.   ,  72.4  , 115.   , 152.   ,  91.2  , 156.   ,\n",
       "        74.9  ,  62.   , 105.3  ,  73.94 ,  85.   , 118.3  ,  72.   ,\n",
       "       147.51 ,  58.   ,  64.   , 126.24 ,  76.9  , 194.3  ,  99.23 ,\n",
       "        89.84 , 123.7  , 118.35 ,  99.   , 241.   , 136.   , 261.4  ,\n",
       "       104.68 ,  37.48 , 104.   ,  63.12 ,  91.7  , 102.5  , 177.6  ,\n",
       "        45.   , 123.37 , 147.8  , 184.   ,  84.48 ,  68.07 ,  74.96 ,\n",
       "       167.6  , 152.87 , 112.2  ,  83.83 , 197.   , 110.4  , 104.55 ,\n",
       "       103.   , 103.3  ,  66.   , 108.6  , 165.   , 163.7  , 116.9  ,\n",
       "        94.93 , 127.   , 198.5  , 179.5  , 120.69 , 121.31 , 138.08 ,\n",
       "       187.7  ,  80.8  ,  86.79 ,  93.87 , 116.6  , 143.   ,  92.7  ,\n",
       "        88.   ,  78.8  ,  64.4  , 125.   , 139.01 , 254.8  , 181.   ,\n",
       "       258.   , 270.9  , 265.   , 157.75 , 101.   , 186.   , 187.4  ,\n",
       "       224.   ,  64.9  , 148.   ,  35.5  ,  89.75 ,  91.72 , 106.   ,\n",
       "        98.97 ,  66.6  ,  86.   ,  65.3  ,  98.82 , 198.25 ,  38.   ,\n",
       "       142.   , 132.   , 174.57 , 178.   , 163.2  , 203.2  , 177.5  ,\n",
       "       175.   ,  57.   ,  80.84 ,  68.4  , 167.67 , 170.63 ,  52.   ,\n",
       "       149.5  ,  48.21 , 201.1  , 100.5  , 144.   , 194.4  , 168.7  ,\n",
       "       104.5  , 103.26 , 116.4  ,  98.79 , 272.   , 235.   , 167.62 ,\n",
       "       170.3  , 139.46 , 158.   , 110.5  ,  82.5  , 141.1  , 197.2  ,\n",
       "       161.   , 194.   , 122.4  , 134.1  , 134.   , 203.   , 135.1  ])"
      ]
     },
     "execution_count": 61,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "df['max_power'] = df['max_power'].str.replace(' bhp', '').astype(float)\n",
    "df['max_power'].unique()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "For the feature brand, take only the first word and remove the rest\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 62,
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "array(['Maruti', 'Skoda', 'Honda', 'Hyundai', 'Toyota', 'Ford', 'Renault',\n",
       "       'Mahindra', 'Tata', 'Chevrolet', 'Fiat', 'Datsun', 'Jeep',\n",
       "       'Mercedes-Benz', 'Mitsubishi', 'Audi', 'Volkswagen', 'BMW',\n",
       "       'Nissan', 'Lexus', 'Jaguar', 'Land', 'MG', 'Volvo', 'Daewoo',\n",
       "       'Kia', 'Force', 'Ambassador', 'Ashok', 'Isuzu', 'Opel', 'Peugeot'],\n",
       "      dtype=object)"
      ]
     },
     "execution_count": 62,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "df['name']=df['name'].str.split(' ').str[0]\n",
    "df['name'].unique()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "Drop the feature torque, simply because Chaky’s company does not understand well about it\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 63,
   "metadata": {},
   "outputs": [],
   "source": [
    "df=df.drop(columns=['torque'])"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 64,
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "Index(['name', 'year', 'selling_price', 'km_driven', 'fuel', 'seller_type',\n",
       "       'transmission', 'owner', 'mileage', 'engine', 'max_power', 'seats'],\n",
       "      dtype='object')"
      ]
     },
     "execution_count": 64,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "df.columns"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 65,
   "metadata": {},
   "outputs": [],
   "source": [
    "df = df[df['owner'] != 5]\n"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "Selling Price Log Transfomations\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 66,
   "metadata": {},
   "outputs": [
    {
     "data": {
      "application/vnd.microsoft.datawrangler.viewer.v0+json": {
       "columns": [
        {
         "name": "index",
         "rawType": "int64",
         "type": "integer"
        },
        {
         "name": "name",
         "rawType": "object",
         "type": "string"
        },
        {
         "name": "year",
         "rawType": "int64",
         "type": "integer"
        },
        {
         "name": "selling_price",
         "rawType": "int64",
         "type": "integer"
        },
        {
         "name": "km_driven",
         "rawType": "int64",
         "type": "integer"
        },
        {
         "name": "fuel",
         "rawType": "object",
         "type": "string"
        },
        {
         "name": "seller_type",
         "rawType": "object",
         "type": "string"
        },
        {
         "name": "transmission",
         "rawType": "object",
         "type": "string"
        },
        {
         "name": "owner",
         "rawType": "int64",
         "type": "integer"
        },
        {
         "name": "mileage",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "engine",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "max_power",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "seats",
         "rawType": "float64",
         "type": "float"
        }
       ],
       "conversionMethod": "pd.DataFrame",
       "ref": "9d4de78a-bf5c-4cad-a245-bbd3652fba30",
       "rows": [
        [
         "0",
         "Maruti",
         "2014",
         "450000",
         "145500",
         "Diesel",
         "Individual",
         "Manual",
         "1",
         "23.4",
         "1248.0",
         "74.0",
         "5.0"
        ],
        [
         "1",
         "Skoda",
         "2014",
         "370000",
         "120000",
         "Diesel",
         "Individual",
         "Manual",
         "2",
         "21.14",
         "1498.0",
         "103.52",
         "5.0"
        ],
        [
         "2",
         "Honda",
         "2006",
         "158000",
         "140000",
         "Petrol",
         "Individual",
         "Manual",
         "3",
         "17.7",
         "1497.0",
         "78.0",
         "5.0"
        ],
        [
         "3",
         "Hyundai",
         "2010",
         "225000",
         "127000",
         "Diesel",
         "Individual",
         "Manual",
         "1",
         "23.0",
         "1396.0",
         "90.0",
         "5.0"
        ],
        [
         "4",
         "Maruti",
         "2007",
         "130000",
         "120000",
         "Petrol",
         "Individual",
         "Manual",
         "1",
         "16.1",
         "1298.0",
         "88.2",
         "5.0"
        ]
       ],
       "shape": {
        "columns": 12,
        "rows": 5
       }
      },
      "text/html": [
       "<div>\n",
       "<style scoped>\n",
       "    .dataframe tbody tr th:only-of-type {\n",
       "        vertical-align: middle;\n",
       "    }\n",
       "\n",
       "    .dataframe tbody tr th {\n",
       "        vertical-align: top;\n",
       "    }\n",
       "\n",
       "    .dataframe thead th {\n",
       "        text-align: right;\n",
       "    }\n",
       "</style>\n",
       "<table border=\"1\" class=\"dataframe\">\n",
       "  <thead>\n",
       "    <tr style=\"text-align: right;\">\n",
       "      <th></th>\n",
       "      <th>name</th>\n",
       "      <th>year</th>\n",
       "      <th>selling_price</th>\n",
       "      <th>km_driven</th>\n",
       "      <th>fuel</th>\n",
       "      <th>seller_type</th>\n",
       "      <th>transmission</th>\n",
       "      <th>owner</th>\n",
       "      <th>mileage</th>\n",
       "      <th>engine</th>\n",
       "      <th>max_power</th>\n",
       "      <th>seats</th>\n",
       "    </tr>\n",
       "  </thead>\n",
       "  <tbody>\n",
       "    <tr>\n",
       "      <th>0</th>\n",
       "      <td>Maruti</td>\n",
       "      <td>2014</td>\n",
       "      <td>450000</td>\n",
       "      <td>145500</td>\n",
       "      <td>Diesel</td>\n",
       "      <td>Individual</td>\n",
       "      <td>Manual</td>\n",
       "      <td>1</td>\n",
       "      <td>23.40</td>\n",
       "      <td>1248.0</td>\n",
       "      <td>74.00</td>\n",
       "      <td>5.0</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>1</th>\n",
       "      <td>Skoda</td>\n",
       "      <td>2014</td>\n",
       "      <td>370000</td>\n",
       "      <td>120000</td>\n",
       "      <td>Diesel</td>\n",
       "      <td>Individual</td>\n",
       "      <td>Manual</td>\n",
       "      <td>2</td>\n",
       "      <td>21.14</td>\n",
       "      <td>1498.0</td>\n",
       "      <td>103.52</td>\n",
       "      <td>5.0</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>2</th>\n",
       "      <td>Honda</td>\n",
       "      <td>2006</td>\n",
       "      <td>158000</td>\n",
       "      <td>140000</td>\n",
       "      <td>Petrol</td>\n",
       "      <td>Individual</td>\n",
       "      <td>Manual</td>\n",
       "      <td>3</td>\n",
       "      <td>17.70</td>\n",
       "      <td>1497.0</td>\n",
       "      <td>78.00</td>\n",
       "      <td>5.0</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>3</th>\n",
       "      <td>Hyundai</td>\n",
       "      <td>2010</td>\n",
       "      <td>225000</td>\n",
       "      <td>127000</td>\n",
       "      <td>Diesel</td>\n",
       "      <td>Individual</td>\n",
       "      <td>Manual</td>\n",
       "      <td>1</td>\n",
       "      <td>23.00</td>\n",
       "      <td>1396.0</td>\n",
       "      <td>90.00</td>\n",
       "      <td>5.0</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>4</th>\n",
       "      <td>Maruti</td>\n",
       "      <td>2007</td>\n",
       "      <td>130000</td>\n",
       "      <td>120000</td>\n",
       "      <td>Petrol</td>\n",
       "      <td>Individual</td>\n",
       "      <td>Manual</td>\n",
       "      <td>1</td>\n",
       "      <td>16.10</td>\n",
       "      <td>1298.0</td>\n",
       "      <td>88.20</td>\n",
       "      <td>5.0</td>\n",
       "    </tr>\n",
       "  </tbody>\n",
       "</table>\n",
       "</div>"
      ],
      "text/plain": [
       "      name  year  selling_price  km_driven    fuel seller_type transmission  \\\n",
       "0   Maruti  2014         450000     145500  Diesel  Individual       Manual   \n",
       "1    Skoda  2014         370000     120000  Diesel  Individual       Manual   \n",
       "2    Honda  2006         158000     140000  Petrol  Individual       Manual   \n",
       "3  Hyundai  2010         225000     127000  Diesel  Individual       Manual   \n",
       "4   Maruti  2007         130000     120000  Petrol  Individual       Manual   \n",
       "\n",
       "   owner  mileage  engine  max_power  seats  \n",
       "0      1    23.40  1248.0      74.00    5.0  \n",
       "1      2    21.14  1498.0     103.52    5.0  \n",
       "2      3    17.70  1497.0      78.00    5.0  \n",
       "3      1    23.00  1396.0      90.00    5.0  \n",
       "4      1    16.10  1298.0      88.20    5.0  "
      ]
     },
     "execution_count": 66,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "df.head()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 67,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Apply log transformation to the selling price\n",
    "df['selling_price'] = np.log(df['selling_price'])"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 68,
   "metadata": {},
   "outputs": [
    {
     "data": {
      "application/vnd.microsoft.datawrangler.viewer.v0+json": {
       "columns": [
        {
         "name": "index",
         "rawType": "int64",
         "type": "integer"
        },
        {
         "name": "name",
         "rawType": "object",
         "type": "string"
        },
        {
         "name": "year",
         "rawType": "int64",
         "type": "integer"
        },
        {
         "name": "selling_price",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "km_driven",
         "rawType": "int64",
         "type": "integer"
        },
        {
         "name": "fuel",
         "rawType": "object",
         "type": "string"
        },
        {
         "name": "seller_type",
         "rawType": "object",
         "type": "string"
        },
        {
         "name": "transmission",
         "rawType": "object",
         "type": "string"
        },
        {
         "name": "owner",
         "rawType": "int64",
         "type": "integer"
        },
        {
         "name": "mileage",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "engine",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "max_power",
         "rawType": "float64",
         "type": "float"
        },
        {
         "name": "seats",
         "rawType": "float64",
         "type": "float"
        }
       ],
       "conversionMethod": "pd.DataFrame",
       "ref": "1f2c91a7-7d97-4987-9a3b-068da9fba13e",
       "rows": [
        [
         "0",
         "Maruti",
         "2014",
         "13.017002861746503",
         "145500",
         "Diesel",
         "Individual",
         "Manual",
         "1",
         "23.4",
         "1248.0",
         "74.0",
         "5.0"
        ],
        [
         "1",
         "Skoda",
         "2014",
         "12.821258284620408",
         "120000",
         "Diesel",
         "Individual",
         "Manual",
         "2",
         "21.14",
         "1498.0",
         "103.52",
         "5.0"
        ],
        [
         "2",
         "Honda",
         "2006",
         "11.970350312009105",
         "140000",
         "Petrol",
         "Individual",
         "Manual",
         "3",
         "17.7",
         "1497.0",
         "78.0",
         "5.0"
        ],
        [
         "3",
         "Hyundai",
         "2010",
         "12.323855681186558",
         "127000",
         "Diesel",
         "Individual",
         "Manual",
         "1",
         "23.0",
         "1396.0",
         "90.0",
         "5.0"
        ],
        [
         "4",
         "Maruti",
         "2007",
         "11.77528972943772",
         "120000",
         "Petrol",
         "Individual",
         "Manual",
         "1",
         "16.1",
         "1298.0",
         "88.2",
         "5.0"
        ]
       ],
       "shape": {
        "columns": 12,
        "rows": 5
       }
      },
      "text/html": [
       "<div>\n",
       "<style scoped>\n",
       "    .dataframe tbody tr th:only-of-type {\n",
       "        vertical-align: middle;\n",
       "    }\n",
       "\n",
       "    .dataframe tbody tr th {\n",
       "        vertical-align: top;\n",
       "    }\n",
       "\n",
       "    .dataframe thead th {\n",
       "        text-align: right;\n",
       "    }\n",
       "</style>\n",
       "<table border=\"1\" class=\"dataframe\">\n",
       "  <thead>\n",
       "    <tr style=\"text-align: right;\">\n",
       "      <th></th>\n",
       "      <th>name</th>\n",
       "      <th>year</th>\n",
       "      <th>selling_price</th>\n",
       "      <th>km_driven</th>\n",
       "      <th>fuel</th>\n",
       "      <th>seller_type</th>\n",
       "      <th>transmission</th>\n",
       "      <th>owner</th>\n",
       "      <th>mileage</th>\n",
       "      <th>engine</th>\n",
       "      <th>max_power</th>\n",
       "      <th>seats</th>\n",
       "    </tr>\n",
       "  </thead>\n",
       "  <tbody>\n",
       "    <tr>\n",
       "      <th>0</th>\n",
       "      <td>Maruti</td>\n",
       "      <td>2014</td>\n",
       "      <td>13.017003</td>\n",
       "      <td>145500</td>\n",
       "      <td>Diesel</td>\n",
       "      <td>Individual</td>\n",
       "      <td>Manual</td>\n",
       "      <td>1</td>\n",
       "      <td>23.40</td>\n",
       "      <td>1248.0</td>\n",
       "      <td>74.00</td>\n",
       "      <td>5.0</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>1</th>\n",
       "      <td>Skoda</td>\n",
       "      <td>2014</td>\n",
       "      <td>12.821258</td>\n",
       "      <td>120000</td>\n",
       "      <td>Diesel</td>\n",
       "      <td>Individual</td>\n",
       "      <td>Manual</td>\n",
       "      <td>2</td>\n",
       "      <td>21.14</td>\n",
       "      <td>1498.0</td>\n",
       "      <td>103.52</td>\n",
       "      <td>5.0</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>2</th>\n",
       "      <td>Honda</td>\n",
       "      <td>2006</td>\n",
       "      <td>11.970350</td>\n",
       "      <td>140000</td>\n",
       "      <td>Petrol</td>\n",
       "      <td>Individual</td>\n",
       "      <td>Manual</td>\n",
       "      <td>3</td>\n",
       "      <td>17.70</td>\n",
       "      <td>1497.0</td>\n",
       "      <td>78.00</td>\n",
       "      <td>5.0</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>3</th>\n",
       "      <td>Hyundai</td>\n",
       "      <td>2010</td>\n",
       "      <td>12.323856</td>\n",
       "      <td>127000</td>\n",
       "      <td>Diesel</td>\n",
       "      <td>Individual</td>\n",
       "      <td>Manual</td>\n",
       "      <td>1</td>\n",
       "      <td>23.00</td>\n",
       "      <td>1396.0</td>\n",
       "      <td>90.00</td>\n",
       "      <td>5.0</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>4</th>\n",
       "      <td>Maruti</td>\n",
       "      <td>2007</td>\n",
       "      <td>11.775290</td>\n",
       "      <td>120000</td>\n",
       "      <td>Petrol</td>\n",
       "      <td>Individual</td>\n",
       "      <td>Manual</td>\n",
       "      <td>1</td>\n",
       "      <td>16.10</td>\n",
       "      <td>1298.0</td>\n",
       "      <td>88.20</td>\n",
       "      <td>5.0</td>\n",
       "    </tr>\n",
       "  </tbody>\n",
       "</table>\n",
       "</div>"
      ],
      "text/plain": [
       "      name  year  selling_price  km_driven    fuel seller_type transmission  \\\n",
       "0   Maruti  2014      13.017003     145500  Diesel  Individual       Manual   \n",
       "1    Skoda  2014      12.821258     120000  Diesel  Individual       Manual   \n",
       "2    Honda  2006      11.970350     140000  Petrol  Individual       Manual   \n",
       "3  Hyundai  2010      12.323856     127000  Diesel  Individual       Manual   \n",
       "4   Maruti  2007      11.775290     120000  Petrol  Individual       Manual   \n",
       "\n",
       "   owner  mileage  engine  max_power  seats  \n",
       "0      1    23.40  1248.0      74.00    5.0  \n",
       "1      2    21.14  1498.0     103.52    5.0  \n",
       "2      3    17.70  1497.0      78.00    5.0  \n",
       "3      1    23.00  1396.0      90.00    5.0  \n",
       "4      1    16.10  1298.0      88.20    5.0  "
      ]
     },
     "execution_count": 68,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "df.head()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "Encoding Labels\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 69,
   "metadata": {},
   "outputs": [],
   "source": [
    "from sklearn.preprocessing import LabelEncoder\n",
    "\n",
    "le=LabelEncoder()\n",
    "df['name']=le.fit_transform(df['name']) \n",
    "df['fuel']=le.fit_transform(df['fuel']) \n",
    "df['seller_type']=le.fit_transform(df['seller_type'])\n",
    "df['transmission']=le.fit_transform(df['transmission']) "
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 70,
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "array([20, 27, 10, 11, 29,  9, 26, 19, 28,  4,  7,  6, 14, 21, 22,  2, 30,\n",
       "        3, 23, 17, 13, 16, 18, 31,  5, 15,  8,  0,  1, 12, 24, 25])"
      ]
     },
     "execution_count": 70,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "df['name'].unique()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "# Plot Testings\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 71,
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "<Axes: xlabel='selling_price', ylabel='count'>"
      ]
     },
     "execution_count": 71,
     "metadata": {},
     "output_type": "execute_result"
    },
    {
     "data": {
      "image/png": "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gOSETgAAkhM6AQBITugEACA5oRMAgOSETgAAkhM6AQBITugEACA5oRMAgOSETgAAkhM6AQBITugEACA5oRMAgOSETgAAkhM6AQBIruRC57PPPhtnnXVWVFdXRyaTiccee6zV/K9//euRyWRaDV/60pdatWlpaYkrr7wy+vfvH717946zzz473n333X24FwAApaXkQueGDRvimGOOiTvuuGOnbb72ta/FqlWrcsOvf/3rVvNra2vj0UcfjYcffjief/75WL9+fZx55pmxZcuW1OUDAJSkboUuIN/GjRsX48aN22WbsrKyqKqq2uG8tWvXxt133x0PPPBAnH766RER8eCDD0ZNTU089dRTMXbs2LzXDABQ6kqup7MtFixYEAMGDIgjjjgiLr/88li9enVu3tKlS2Pz5s0xZsyY3LTq6uoYOnRoLFq0aKfrbGlpiebm5lYDAACf6nShc9y4cfHTn/40fvOb38Stt94aS5YsiVNPPTVaWloiIqKxsTF69OgRBxxwQKvlKisro7GxcafrnTVrVvTt2zc31NTUJN0PAICOpOROr+/OBRdckHs8dOjQOP7442PQoEExb968GD9+/E6Xy2azkclkdjp/+vTpMWXKlNx4c3Oz4AkA8P91up7ObQ0cODAGDRoUb7zxRkREVFVVxaZNm6KpqalVu9WrV0dlZeVO11NWVhZ9+vRpNQAA8KlOHzo/+OCDWLlyZQwcODAiIoYPHx7du3eP+vr6XJtVq1bFyy+/HKNGjSpUmQAAHVrJhc7169fH8uXLY/ny5RERsWLFili+fHm88847sX79+rjqqqvihRdeiLfffjsWLFgQZ511VvTv3z/+/u//PiIi+vbtGxMnToypU6fG008/HcuWLYtLL700hg0blrubHaDUDL/6/kKXAJS4kgudL774Yhx33HFx3HHHRUTElClT4rjjjovrrrsuunbtGi+99FKcc845ccQRR8SECRPiiCOOiBdeeCEqKipy67j99tvj3HPPjfPPPz9OOumk6NWrVzz++OPRtWvXQu0WO+BLEgA6jpK7kWj06NGRzWZ3Ov/JJ5/c7Tp69uwZc+fOjblz5+azNACATqvkejoBACg+QicAAMkJnQAAJCd0AgCQnNAJAEByQicAe8TPlgHtIXQCAJCc0AkAQHJCJwAAyQmdAAAkJ3QCAJCc0AkAQHJCJwAAyQmdAAAkJ3QCAJCc0AkAQHJCJwAAyQmdAAAkJ3QCAJCc0AkAQHJCJwAAyQmdAAAkJ3QCAJCc0AkAQHJCJwAAyQmdAAAkJ3QCAJCc0AkAQHJCJwAAyQmdAAAkJ3QCAJCc0AkAQHJFEzpPPfXUWLNmzXbTm5ub49RTT933BQEAkDdFEzoXLFgQmzZt2m76xx9/HM8991wBKgIAIF+6FbqAP/zhD7nHf/zjH6OxsTE3vmXLlnjiiSfi4IMPLkRpAADkScFD57HHHhuZTCYymcwOT6OXl5fH3LlzC1AZAAD5UvDQuWLFishms3HYYYfF7373uzjooINy83r06BEDBgyIrl27FrBCAAD2VsFD56BBgyIiYuvWrQWuBACAVAoeOv/an/70p1iwYEGsXr16uxB63XXXFagqAAD2VtGEzrvuuiv++Z//Ofr37x9VVVWRyWRy8zKZjNAJANCBFU3ovPnmm+OWW26Ja665ptClAACQZ0XzO51NTU1x3nnnFboMAAASKJrQed5558X8+fMLXQYAAAkUzen1ww8/PK699tpYvHhxDBs2LLp3795q/ne+850CVQYAwN4qmtD54x//OPbbb79oaGiIhoaGVvMymYzQCQDQgRVN6FyxYkWhSwAAIJGiuaYTAIDSVTQ9nZdddtku5//kJz/ZR5UAAJBvRRM6m5qaWo1v3rw5Xn755VizZk2ceuqpBaoKAIB8KJrQ+eijj243bevWrTFp0qQ47LDDClARAAD5UtTXdHbp0iUmT54ct99+e6FLAQBgLxR16IyIePPNN+OTTz4pdBkAAOyFojm9PmXKlFbj2Ww2Vq1aFfPmzYsJEyYUqCoAAPKhaELnsmXLWo136dIlDjrooLj11lt3e2c7AADFrWhC5zPPPFPoEgAASKRoQudn3n///Xj99dcjk8nEEUccEQcddFChSwIAYC8VzY1EGzZsiMsuuywGDhwYX/nKV+Lkk0+O6urqmDhxYnz00UeFLg8AgL1QNKFzypQp0dDQEI8//nisWbMm1qxZE7/4xS+ioaEhpk6dWujyAADYC0Vzev0///M/45FHHonRo0fnpv3d3/1dlJeXx/nnnx933nln4YoDAGCvFE1P50cffRSVlZXbTR8wYIDT6wAAHVzRhM6RI0fG9ddfHx9//HFu2saNG+OGG26IkSNHFrAyAAD2VtGcXp8zZ06MGzcuDjnkkDjmmGMik8nE8uXLo6ysLObPn1/o8gAA2AtFEzqHDRsWb7zxRjz44IPx2muvRTabjQsvvDAuueSSKC8vL3R5AADshaIJnbNmzYrKysq4/PLLW03/yU9+Eu+//35cc801BaoMAIC9VTTXdP77v/97HHnkkdtNP/roo+NHP/pRASoCACBfiiZ0NjY2xsCBA7ebftBBB8WqVasKUBEAAPlSNKGzpqYmFi5cuN30hQsXRnV1dQEqAgAgX4rmms5vfOMbUVtbG5s3b45TTz01IiKefvrpmDZtmv9IBADQwRVN6Jw2bVp8+OGHMWnSpNi0aVNERPTs2TOuueaamD59eoGrAwBgbxTN6fVMJhP/9m//Fu+//34sXrw4/vu//zs+/PDDuO6669q1nmeffTbOOuusqK6ujkwmE4899lir+dlsNurq6qK6ujrKy8tj9OjR8corr7Rq09LSEldeeWX0798/evfuHWeffXa8++67e7uLAACdVtGEzs/st99+ccIJJ8TQoUOjrKys3ctv2LAhjjnmmLjjjjt2OH/27Nlx2223xR133BFLliyJqqqqOOOMM2LdunW5NrW1tfHoo4/Gww8/HM8//3ysX78+zjzzzNiyZcse7xcAQGdWNKfX82XcuHExbty4Hc7LZrMxZ86cmDFjRowfPz4iIu67776orKyMhx56KL75zW/G2rVr4+67744HHnggTj/99IiIePDBB6OmpiaeeuqpGDt27D7bFwCAUlF0PZ0prVixIhobG2PMmDG5aWVlZXHKKafEokWLIiJi6dKlsXnz5lZtqqurY+jQobk2AAC0T8n1dO5KY2NjRERUVla2ml5ZWRl//vOfc2169OgRBxxwwHZtPlt+R1paWqKlpSU33tzcnK+yAQA6vE7V0/mZTCbTajybzW43bVu7azNr1qzo27dvbqipqclLrQAApaBThc6qqqqIiO16LFevXp3r/ayqqopNmzZFU1PTTtvsyPTp02Pt2rW5YeXKlXmuHgCg4+pUoXPw4MFRVVUV9fX1uWmbNm2KhoaGGDVqVEREDB8+PLp3796qzapVq+Lll1/OtdmRsrKy6NOnT6sBAIBPldw1nevXr4//+Z//yY2vWLEili9fHv369YvPfe5zUVtbGzNnzowhQ4bEkCFDYubMmdGrV6+4+OKLIyKib9++MXHixJg6dWoceOCB0a9fv7jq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iisKXRoAQIcidO7CBRdcEB988EHceOONsWrVqhg6dGj8+te/jkGDBhW6NACADsWNRAk1NzfHmWeeGSNGjIhsNhuLFy+OkSNH7vbxCSecEEuWLGlT23w9LsQ2C71927RN27RN27TNHT0uKyuLa6+9NsrKygodJUqK0AkAQHKukgUAIDmhEwCA5IROAACSa/fd63Pnzo3rrrsu1qxZk6AcAACKWVVVVUycODGuv/766N69e5uXa3fobGpqiurq6qisrIzXX3+91bz99tsv1q9f395VAgBQpLp06RJbt26NLl26xJQpU+JLX/pSTJo0KbZu3RozZ85s83r26u71TCbTanzatGkxe/bsPV0dAABFpnfv3rFx48bYunVrHHLIIfHOO+/E1KlTY8mSJe36l995vaZz5cqV+VwdAAAFtmHDhti6dWtERLz77rvR0NAQTzzxRJxyyintWk9eQ+eHH36Yz9UBAFBkvvrVr8bJJ58cN954Y7uWc/c6AABtVllZGfPmzYsf/OAH7Vour6GzX79++VwdAABFZu3atfG9730v6urqYsuWLW1eLq+hs6amJp+rAwAgkWOPPXa7aV27dt1u2oEHHph7PHDgwBg4cGBks9nYvHlztOd+9Hb/ZFJjY2M8+eST8ec//3m7eT/96U/buzoAAArgpZde2m7ajnouP/jgg9zj1atXxyWXXBLTp0+PCy64ILp1a3uUbPdPJs2ZMycmT57cnkUAACgBZWVl8fnPfz4uvfTSmDx5cvTs2bPNy+7V73QCAEBbuHsdAIDkhE4AAJITOgEASE7oBAAgOaETAIDkhE4AAJITOgEASE7oBAAgOaETKBlvv/12ZDKZWL58eURELFiwIDKZTKxZsyYiIu69997Yf//9C1Zfe2xbO0BHJ3QCncYFF1wQf/rTnwpdRpuMGjUqVq1aFX379i10KQB50fb/0g7QwZWXl0d5eXmhy9itzZs3R48ePaKqqqrQpQDkjZ5OoOg88sgjMWzYsCgvL48DDzwwTj/99NiwYUNERNxzzz1x1FFHRc+ePePII4+MH/7wh21e77an1+vq6uLYY4+NBx54IA499NDo27dvXHjhhbFu3bpcm3Xr1sUll1wSvXv3joEDB8btt98eo0ePjtra2jZt89BDD42bbropLr744thvv/2iuro65s6d26pNJpOJH/3oR3HOOedE79694+abb97h6fWFCxfGKaecEr169YoDDjggxo4dG01NTRERkc1mY/bs2XHYYYdFeXl5HHPMMfHII4+0+bkBSE3oBIrKqlWr4qKLLorLLrssXn311ViwYEGMHz8+stls3HXXXTFjxoy45ZZb4tVXX42ZM2fGtddeG/fdd98eb+/NN9+Mxx57LH71q1/Fr371q2hoaIjvfe97uflTpkyJhQsXxi9/+cuor6+P5557Ln7/+9+3axvf//7344tf/GL8/ve/j+nTp8fkyZOjvr6+VZvrr78+zjnnnHjppZfisssu224dy5cvj9NOOy2OPvroeOGFF+L555+Ps846K7Zs2RIREf/6r/8a99xzT9x5553xyiuvxOTJk+PSSy+NhoaGPXhWABLIAhSRpUuXZiMi+/bbb283r6amJvvQQw+1mnbTTTdlR44cmc1ms9kVK1ZkIyK7bNmybDabzT7zzDPZiMg2NTVls9ls9p577sn27ds3t+z111+f7dWrV7a5uTk37eqrr86OGDEim81ms83Nzdnu3btnf/7zn+fmr1mzJturV6/sv/zLv7RpfwYNGpT92te+1mraBRdckB03blxuPCKytbW1rdpsW/tFF12UPemkk3a4jfXr12d79uyZXbRoUavpEydOzF500UVtqhMgNdd0AkXlmGOOidNOOy2GDRsWY8eOjTFjxsQ//uM/xieffBIrV66MiRMnxuWXX55r/8knn+zVzTaHHnpoVFRU5MYHDhwYq1evjoiIt956KzZv3hwnnnhibn7fvn3jC1/4Qru2MXLkyO3G58yZ02ra8ccfv8t1LF++PM4777wdzvvjH/8YH3/8cZxxxhmtpm/atCmOO+64dtUKkIrQCRSVrl27Rn19fSxatCjmz58fc+fOjRkzZsTjjz8eERF33XVXjBgxYrtl9lT37t1bjWcymdi6dWtEfHqd5GfT/tpn0/fGtuvs3bv3Ltvv6gaoz+qdN29eHHzwwa3mlZWV7WGFAPnlmk6g6GQymTjppJPihhtuiGXLlkWPHj1i4cKFcfDBB8dbb70Vhx9+eKth8ODBSer4/Oc/H927d4/f/e53uWnNzc3xxhtvtGs9ixcv3m78yCOPbNc6vvjFL8bTTz+9w3l/8zd/E2VlZfHOO+9s99zU1NS0azsAqejpBIrKb3/723j66adjzJgxMWDAgPjtb38b77//fhx11FFRV1cX3/nOd6JPnz4xbty4aGlpiRdffDGamppiypQpea+loqIiJkyYEFdffXX069cvBgwYENdff3106dJlu57KXVm4cGHMnj07zj333Kivr4+f//znMW/evHbVMn369Bg2bFhMmjQprrjiiujRo0c888wzcd5550X//v3jqquuismTJ8fWrVvjy1/+cjQ3N8eiRYtiv/32iwkTJrR31wHyTugEikqfPn3i2WefjTlz5kRzc3MMGjQobr311hg3blxERPTq1Su+//3vx7Rp06J3794xbNiwNv980Z647bbb4oorrogzzzwz+vTpE9OmTYuVK1dGz54927yOqVOnxtKlS+OGG26IioqKuPXWW2Ps2LHtquOII46I+fPnx3e/+9048cQTo7y8PEaMGBEXXXRRRETcdNNNMWDAgJg1a1a89dZbsf/++8ff/u3fxne/+912bQcglUw2HxcnAXQSGzZsiIMPPjhuvfXWmDhx4m7bH3rooVFbW5s0GAN0BHo6AXZh2bJl8dprr8WJJ54Ya9eujRtvvDEiIs4555wCVwbQsQidALvxgx/8IF5//fXo0aNHDB8+PJ577rno379/PPfcc7nT/juyfv36fVglQHFzeh1gD23cuDH+8pe/7HT+4Ycfvg+rAShuQicAAMn5nU4AAJITOgEASE7oBAAgOaETAIDkhE4AAJITOgEASE7oBAAgOaETAIDk/h84TsWxrk2uQAAAAABJRU5ErkJggg==",
      "text/plain": [
       "<Figure size 640x480 with 1 Axes>"
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    }
   ],
   "source": [
    "sns.countplot(data=df, x='selling_price')"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 72,
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "<seaborn.axisgrid.FacetGrid at 0x323d98310>"
      ]
     },
     "execution_count": 72,
     "metadata": {},
     "output_type": "execute_result"
    },
    {
     "data": {
      "image/png": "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tkBoa/szMjKs6dOn21KPHdraB7feeqt1xx132FNQGxhRA+2orq6Ww+Hotc+Bb2xs1FNPPaXo6GiNGDHC7nICpqWlRXPmzNH999+vSy+91O5ybLFz507169dPQ4YM0fz581VVVWV3SQHT0tKil19+WUOGDNGkSZPUr18/jR49+pSnSLoaQQ204ZtvvtHPfvYzzZ4925gH8wfKSy+9pHPPPVdhYWFau3atCgsLFR8fb3dZAfPLX/5SQUFBuueee+wuxRaTJ0/W//zP/+j111/X6tWrtXv3bl133XVqaGiwu7SAqKqqUl1dnR599FFdf/312r59u2666SbNmDFDRUVFttTUIx4hCvhTU1OTZs2apZaWFq1fv97ucgLu2muvVWlpqY4ePaqnn35aM2fO1Lvvvqt+/frZXVqXKykp0a9+9Svt2bOnV77yVvrukcwnpKSkaNSoURowYIBefvllzZgxw8bKAqOlpUWSNH36dN13332SpMsuu0zFxcV68sknNW7cuIDXxIga+CdNTU2aOXOmKioqVFhY2OtG05IUERGhwYMH66qrrtKGDRsUFBSkDRs22F1WQLz11luqqqpS//79FRQUpKCgIB06dEhLlizRwIED7S7PFi6XSwMGDNCBAwfsLiUg4uPjFRQUpGHDhvm0X3LJJbZd9c2IGvj/ToT0gQMH9MYbbyguLs7ukoxgWVavOew5Z84cpaWl+bRNmjRJc+bM0b/927/ZVJW9jh07psOHD8vlctldSkCEhIToiiuu0P79+33aP/roI9te9ERQ9xJ1dXX6+OOPvfMVFRUqLS1VbGys+vfvry+//FKfffaZ977hEz+kTqdTTqfTlpr97VT7IDExUT/60Y+0Z88evfTSS2publZlZaUkKTY2ViEhIXaV7Ven2gdxcXF65JFHNG3aNLlcLh07dkzr16/XkSNHdMstt9hYtX+d7nfh5D/QgoOD5XQ6NXTo0ECX2iVOtf2xsbHKzs7WzTffLJfLpU8//VQPPPCA4uPjddNNN9lYtX+d7mfg/vvv16233qof/OAHuvbaa/Xqq6/qD3/4g3bu3GlPwXZfdo7AeOONNyxJraaMjAzLsixr48aNbS5fsWKFrXX706n2wYnb0tqa3njjDbtL95tT7YP6+nrrpptushITE62QkBDL5XJZ06ZNs9577z27y/ar0/0unKyn3Z51qu3/+uuvrfT0dOv888+3goODrf79+1sZGRnWZ599ZnfZfnUmPwMbNmywBg8ebIWFhVkjRoywnn/+edvq5TWXAAAYjIvJAAAwGEENAIDBCGoAAAxGUAMAYDCCGgAAgxHUAAAYjKAGAMBgBDUAAAYjqIEe5tNPP5XD4VBpaamk794t7HA49NVXX0mSNm3a1G3esX1y7UBvRFADvcytt96qjz76yO4yzsjYsWPldrsVHR1tdymAbXgpB9DLhIeHKzw83O4yTqupqUkhISE95qUwQGcxogYM9bvf/U6pqakKDw9XXFyc0tLSdPz4cUnSxo0bdckllygsLEwXX3yx1q9ff8brPfnQd3Z2ti677DI9++yzGjhwoKKjozVr1izV1tZ6+9TW1ur2229XRESEXC6X1q5dq/HjxyszM/OMvnPgwIF6+OGHNXv2bJ177rlKTExUfn6+Tx+Hw6Enn3xS06dPV0REhH7xi1+0eej77bff1rhx49S3b1/FxMRo0qRJ8ng8kr57JeeqVat04YUXKjw8XCNGjNDvfve7M943gIkIasBAbrdbt912m37yk5+ovLxcO3fu1IwZM2RZlp5++mktX75cjzzyiMrLy5WTk6MHH3xQmzdv7vT3HTx4UM8//7xeeuklvfTSSyoqKtKjjz7qXb548WK9/fbbevHFF1VYWKi33npLe/bs6dB3PPbYYxo+fLj27NmjZcuW6b777lNhYaFPnxUrVmj69Onau3evfvKTn7RaR2lpqSZMmKBLL71Uf/rTn7Rr1y5NnTpVzc3NkqSf//zn2rhxo5544gnt27dP9913n+644w4VFRV1Yq8AhrDtvV0A2lVSUmJJsj799NNWy5KSkqytW7f6tD388MPWmDFjLMuyvK/s/OCDDyzL+scr/Twej2VZ373SNDo62vvZFStWWH379rVqamq8bffff781evRoy7Isq6amxgoODrZ++9vfepd/9dVXVt++fa177733jLZnwIAB1vXXX+/Tduutt1qTJ0/2zkuyMjMzffqcXPttt91mXX311W1+R11dnRUWFmYVFxf7tM+dO9e67bbbzqhOwEScowYMNGLECE2YMEGpqamaNGmS0tPT9aMf/UjffvutDh8+rLlz52r+/Pne/t9+++1ZXXA1cOBARUZGeuddLpeqqqokSZ988omampp05ZVXepdHR0dr6NChHfqOMWPGtJrPy8vzaRs1atQp11FaWqpbbrmlzWV/+ctf9M0332jixIk+7Y2Njbr88ss7VCtgEoIaMFCfPn1UWFio4uJibd++Xfn5+Vq+fLn+8Ic/SJKefvppjR49utVnOis4ONhn3uFwqKWlRdJ3531PtP0zyw+vsj95nREREafsf6qL4E7U+/LLL+uCCy7wWRYaGtrJCgH7cY4aMJTD4dDVV1+tlStX6oMPPlBISIjefvttXXDBBfrkk080ePBgn2nQoEFdUsdFF12k4OBgvffee962mpoaHThwoEPreeedd1rNX3zxxR1ax/Dhw/Xaa6+1uWzYsGEKDQ3VZ5991mrfJCUldeh7AJMwogYM9O677+q1115Tenq6+vXrp3fffVdffPGFLrnkEmVnZ+uee+5RVFSUJk+erIaGBr3//vvyeDxavHix32uJjIxURkaG7r//fsXGxqpfv35asWKFzjnnnFYj4lN5++23tWrVKt14440qLCzUb3/7W7388ssdqmXZsmVKTU3VwoULdeeddyokJERvvPGGbrnlFsXHxysrK0v33XefWlpadM0116impkbFxcU699xzlZGR0dFNB4xAUAMGioqK0ptvvqm8vDzV1NRowIABWr16tSZPnixJ6tu3rx577DEtXbpUERERSk1NPeNbpTpjzZo1uvPOOzVlyhRFRUVp6dKlOnz4sMLCws54HUuWLFFJSYlWrlypyMhIrV69WpMmTepQHUOGDNH27dv1wAMP6Morr1R4eLhGjx6t2267TZL08MMPq1+/fsrNzdUnn3yi8847T//yL/+iBx54oEPfA5jEYfnjRBOAXuX48eO64IILtHr1as2dO/e0/QcOHKjMzMwu/WMC6KkYUQM4rQ8++EB//etfdeWVV6q6uloPPfSQJGn69Ok2Vwb0fAQ1gDPy+OOPa//+/QoJCdHIkSP11ltvKT4+Xm+99Zb3kHxb6urqAlgl0PNw6BvAWamvr9fnn3/e7vLBgwcHsBqg5yGoAQAwGPdRAwBgMIIaAACDEdQAABiMoAYAwGAENQAABiOoAQAwGEENAIDB/h9xJ6lluX3wAAAAAABJRU5ErkJggg==",
      "text/plain": [
       "<Figure size 500x500 with 1 Axes>"
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    }
   ],
   "source": [
    "sns.displot(data = df, x = 'selling_price')"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "# Feature Selections\n",
    "\n",
    "Choosing features\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 73,
   "metadata": {},
   "outputs": [
    {
     "data": {
      "image/png": "iVBORw0KGgoAAAANSUhEUgAABJwAAALyCAYAAACfAM7MAAAAOnRFWHRTb2Z0d2FyZQBNYXRwbG90bGliIHZlcnNpb24zLjEwLjAsIGh0dHBzOi8vbWF0cGxvdGxpYi5vcmcvlHJYcgAAAAlwSFlzAAAPYQAAD2EBqD+naQABAABJREFUeJzs3Xd4FMUbwPHv3aX33kgvlBAIvfcqSJOqKE2KiIqIiGIDFOUnKiq9SlOkg/Tem/TeO4RAeiXtkvv9Eblw5EKRS8LB+3mee+TmZvZm1sne7rszswqNRqNBCCGEEEIIIYQQQggDURZ3BYQQQgghhBBCCCHEi0UCTkIIIYQQQgghhBDCoCTgJIQQQgghhBBCCCEMSgJOQgghhBBCCCGEEMKgJOAkhBBCCCGEEEIIIQxKAk5CCCGEEEIIIYQQwqAk4CSEEEIIIYQQQgghDEoCTkIIIYQQQgghhBDCoCTgJIQQQgghhBBCCCEMSgJOQgghxAvixIkT9OrVi4CAACwsLLCxsaFSpUqMGTOGuLi44q6eju3bt6NQKNi+fftTlz1z5gwjRozg2rVr+T7r2bMn/v7+z1y//0KhUKBQKOjZs6fez7/55httHn11f5y9e/cyYsQIEhISnqqcv79/gXUSQgghhCgsEnASQgghXgDTp0+ncuXKHDx4kE8++YT169ezfPlyOnXqxJQpU+jdu3dxV9Fgzpw5w8iRI/UGbb766iuWL19e9JX6l62tLYsXLyY5OVknXaPRMHv2bOzs7P7ztvfu3cvIkSOfOuC0fPlyvvrqq//8vUIIIYQQ/4UEnIQQQggjt2/fPt59912aNGnC4cOHGTBgAA0aNKBp06YMGzaMc+fO0atXL4N817179/SmZ2dnk5GRYZDveBZBQUFUrFix2L6/bdu2aDQaFixYoJO+detWrl69SpcuXYqsLmlpaQBUrFiRoKCgIvteIYQQQgiQgJMQQghh9L7//nsUCgXTpk3D3Nw83+dmZma0adNG+z4nJ4cxY8ZQunRpzM3NcXNzo3v37ty6dUunXIMGDQgLC2Pnzp3UqlULKysr3n77ba5du4ZCoWDMmDGMGjWKgIAAzM3N2bZtGwCHDh2iTZs2ODk5YWFhQcWKFVm0aNFj23Ho0CFef/11/P39sbS0xN/fnzfeeIPr169r88yePZtOnToB0LBhQ+0UtdmzZwP6p9Slp6czbNgwAgICMDMzo0SJErz33nv5Rgr5+/vTqlUr1q9fT6VKlbC0tKR06dL8/vvvj637ffb29rz22mv5yvz+++/Url2bkiVL5iuzadMm2rZti7e3NxYWFgQHB/POO+8QExOjzTNixAg++eQTAAICArTtvj8l8X7dly1bRsWKFbGwsGDkyJHazx6cUte/f38sLCw4fPiwNi0nJ4fGjRvj7u5OZGTkE7dXCCGEEKIgJsVdASGEEEL8d9nZ2WzdupXKlSvj4+PzRGXeffddpk2bxvvvv0+rVq24du0aX331Fdu3b+fIkSO4uLho80ZGRvLWW28xdOhQvv/+e5TKvHtV48aNo2TJkvz000/Y2dkREhLCtm3beOWVV6hevTpTpkzB3t6eBQsW0KVLF+7du/fItYSuXbtGqVKleP3113FyciIyMpLJkydTtWpVzpw5g4uLC6+++irff/89n3/+ORMnTqRSpUoABY7g0Wg0tGvXji1btjBs2DDq1q3LiRMnGD58OPv27WPfvn06Qbrjx4/z8ccf89lnn+Hu7s6MGTPo3bs3wcHB1KtX74n2b+/evWncuDFnz56lTJkyJCQksGzZMiZNmkRsbGy+/JcvX6ZmzZr06dMHe3t7rl27xtixY6lTpw4nT57E1NSUPn36EBcXx/jx41m2bBmenp4AhIaGardz5MgRzp49y5dffklAQADW1tZ66/frr7/yzz//0LlzZw4fPoyDgwMjR45k+/btrF+/XrttIYQQQohnohFCCCGE0bpz544G0Lz++utPlP/s2bMaQDNgwACd9H/++UcDaD7//HNtWv369TWAZsuWLTp5r169qgE0QUFBmszMTJ3PSpcuralYsaImKytLJ71Vq1YaT09PTXZ2tkaj0Wi2bdumATTbtm0rsK5qtVqTkpKisba21vz222/a9MWLFxdYtkePHho/Pz/t+/Xr12sAzZgxY3TyLVy4UANopk2bpk3z8/PTWFhYaK5fv65NS0tL0zg5OWneeeedAut5H6B57733NDk5OZqAgADNkCFDNBqNRjNx4kSNjY2NJjk5WfPjjz9qAM3Vq1f1biMnJ0eTlZWluX79ugbQ/P3339rPHlXWz89Po1KpNOfPn9f7WY8ePXTSLl68qLGzs9O0a9dOs3nzZo1SqdR8+eWXj22jEEIIIcSTkil1QgghxEvk/rS3h0ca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9GnhRujPnz+HjY3yJuVhYWF49uwZKlQoaBQvlUoxZswYLFy4EHfv3n2njAALTkREREREREREasPKygpWVlZv3c7Hxwepqak4f/486tTJX3X23LlzSE1NRf369ZVep1evXmjWrJnCWMuWLdGrVy/07dv3vXKy4EREREREREREVMq4u7ujVatWGDBgAFasWAEAGDhwIL788kuFFerc3NwwZ84cdOrUCZaWlrC0tFS4HW1tbdja2r5xVTtl1HqVOiIiIiIiIiKikiDIBNF+PpY//vgDnp6eaNGiBVq0aAEvLy9s3LhRYZvo6GikpqaW+N/mDCciIiIiIiIiolLIwsICmzZteuM2b1ud7336Nr2KBSciIiIiIiIi+uy9rfBC74en1BERERERERERUYliwYmIiIiIiIiIiEoUT6kjIiIiIiIios+eIJOJHaFU4QwnIiIiIiIiIiIqUZzhRERERERERESfPZmMTcNLEmc4ERERERERERFRieIMJyIiIiIiIiL67AkCZziVJM5wIiIiIiIiIiKiEsWCExERERERERERlSieUkdEREREREREnz2BTcNLFAtOaqaazWOxI6ila6nOYkdQO5UGzhI7glqqIdwRO4LaCU4rI3YEtdSusdgJ1E+zGh5iR1BLmXnZYkdQOweepYkdQS3pediIHUHtVLz5j9gR1NJtt+ZiR1A7lXKjxY5AaogFJyIiIiIiIiL67HGGU8liDyciIiIiIiIiIipRLDgREREREREREVGJ4il1RERERERERPTZkwkysSOUKpzhREREREREREREJYoznIiIiIiIiIjos8em4SWLM5yIiIiIiIiIiKhEcYYTEREREREREX32OMOpZHGGExERERERERERlSgWnIiIiIiIiIiIqETxlDoiIiIiIiIi+uwJAk+pK0mc4URERERERERERCWKM5yIiIiIiIiI6LMnk8nEjlCqcIYTERERERERERGVKBaciIiIiIiIiIioRPGUOiIiIiIiIiL67AkyNg0vSZzhREREREREREREJYoznIiIiIiIiIjosycIbBpekjjDiYiIiIiIiIiIShRnOBERERERERHRZ489nEoWC04fybRp0/DXX38hIiJC7CjFcmDfHvy1cyuSkxJh7+AI/4HDUKWql9Jtk5ISsTZoGWLu3EL840do274T+g/6XmGbSRNG4frVK4WuW7N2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wevY85eZ6L7piPz3jZduYeOlW6hZ3gpBX/t+svv2sfB47eMzrVkVPkcLvpD2mPcjAODBhl2I9J9Y1NXoIxBk6nPspg4kgvB6+1RSZVExj8SOoJZiUm3evhEpqGRa9Op7VDQdQX1PNRDLLzvLvH0jKqT7l6WpWfSnoSXhQWRxZOapb88esSxfzeO14ljvsVrsCGrnUbNBYkdQS7fdil7tmZRrmxstdoRPonnPS6L97X/+qCna3/5Y3rwONBERERERERER0Xv6bE+pIyIiIiIiIiL6D5uGlyzOcCIiIiIiIiIiohLFGU5ERERERERE9NkTBPZ7LEmc4URERERERERERCWKM5yIiIiIiIiI6LMnYw+nEsUZTkREREREREREVKJYcCIiIiIiIiIiohLFU+qIiIiIiIiI6LMnyNg0vCRxhhMREREREREREZUoznAiIiIiIiIios+ewKbhJYoznIiIiIiIiIiIqESx4ERERERERERERCWKp9QRERERERER0WdPENg0vCRxhhMREREREREREZUoznAiIiIiIiIios8em4aXLM5wIiIiIiIiIiKiEsUZTkRERERERET02RNk7OFUkjjDiYiIiIiIiIiIShQLTkREREREREREVKIkgiCwKxZ9sOzsbMyZMwcTJ06Erq6u2HHUAvdZ8XC/vT/us+Lhfnt/3GfFw/32/rjPiof77f1xnxUP99v74z6j0ogFJyoRaWlpMDU1RWpqKkxMTMSOoxa4z4qH++39cZ8VD/fb++M+Kx7ut/fHfVY83G/vj/useLjf3h/3GZVGPKWOiIiIiIiIiIhKFAtORERERERERERUolhwIiIiIiIiIiKiEsWCE5UIXV1dTJ06lQ3u3gP3WfFwv70/7rPi4X57f9xnxcP99v64z4qH++39cZ8VD/fb++M+o9KITcOJiIiIiIiIiKhEcYYTERERERERERGVKBaciIiIiIiIiIioRLHgREREREREREREJYoFJyIiIiIiIiIiKlEsOBF9IoIg4N69e8jMzBQ7ChEREREREdFHxYIT0SciCAIqVqyIhw8fih2FiOijyMrKEjsClVK5ublwdnbGjRs3xI5Cn4mUlBSsWrUKEydORFJSEgDg8uXLePTokcjJVFNeXh7Wr1+PJ0+eiB1FrUmlUkRERCA5OVnsKEQlQkvsAKTeYmJisHbtWsTExGDRokWwtrbGoUOHYG9vjypVqogdT6VoaGigYsWKSExMRMWKFcWOo3bCwsKwYsUKxMTEYMeOHShXrhw2btwIJycnNGzYUOx4pKa8vb0hkUjeadvLly9/5DTqSSaTYdasWVi+fDmePn2KW7duwdnZGZMnT4ajoyP8/f3FjqiSUlJScP78eTx79gwymUzhsu+++06kVKpLW1sb2dnZ7/x8JeWysrKgp6cndgyVFxkZiWbNmsHU1BR3797FgAEDYGFhgd27d+PevXvYsGGD2BFVjpaWFoYMGYKoqCixo6iVkSNHwtPTE/7+/pBKpWjSpAlOnz4NAwMD7Nu3D76+vmJHJPogLDhRsYWGhqJ169Zo0KABTpw4gVmzZsHa2hqRkZFYtWoVduzYIXZElTN37lyMGzcOy5YtQ9WqVcWOozZ27tyJXr16oWfPnggPD0d2djYA4MWLF5g9ezYOHDggckLVdevWLYSEhCj9UDtlyhSRUqmOjh07ih1B7c2cORPr16/H3LlzMWDAAPm4p6cnAgMDWXBSYu/evejZsyfS09NhbGysUESRSCQsOBVh+PDh+N///odVq1ZBS4uHsO+KReH3N3r0aPTp0wdz586FsbGxfLx169bo0aOHiMlUW926dREREQEHBwexo6iNHTt24NtvvwWQ/94QFxeHmzdvYsOGDZg0aRJOnTolckKiDyMRBEEQOwSpJx8fH3Tt2hWjR4+GsbExrly5AmdnZ1y4cAEdO3bklGMlzM3NkZGRgby8POjo6EBfX1/h8v+mbJMib29vjBo1Ct99953CYy0iIgKtWrXi9O0iBAUFYciQIbCysoKtrW2hD7WcsUMlwdXVFStWrICfn5/C8/PmzZvw8fHhaQFKVKpUCW3atMHs2bNhYGAgdhy10alTJxw9ehRGRkbw9PSEoaGhwuW7du0SKZlqmzFjBtavX48ZM2ZgwIABuHbtGpydnbFt2zYEBgbizJkzYkdUOaamprh8+TJcXFwUXtfu3buHypUr8/ThImzfvh0//PADRo0ahZo1axZ6jnp5eYmUTHXp6enhzp07KF++PAYOHAgDAwMsXLgQcXFxqFatGtLS0sSOSPRB+PUQFdvVq1fx559/FhovU6YMEhMTRUik+hYuXCh2BLUUHR2Nxo0bFxo3MTFBSkrKpw+kJmbOnIlZs2ZhwoQJYkdRGykpKdixYwdiYmIwbtw4WFhY4PLly7CxsUG5cuXEjqeSHj16BFdX10LjMpkMubm5IiRSfY8ePUJAQACLTe/JzMwMX331ldgx1M6GDRuwcuVK+Pn5YfDgwfJxLy8v3Lx5U8RkqktPT0/pB/3o6GiUKVNGhETqoVu3bgCAgIAA+ZhEIoEgCJBIJJBKpWJFU1k2Nja4ceMG7OzscOjQIfz+++8AgIyMDGhqaoqcjujDseBExWZmZob4+Hg4OTkpjIeHh/ODWRF69+4tdgS1ZGdnhzt37sDR0VFh/OTJk3B2dhYnlBpITk5G165dxY6hNtizo3iqVKmCsLCwQqdQbN++Hd7e3iKlUm0tW7bExYsX+fr1ntauXSt2BLXEovD769ChA2bMmIFt27YByC+a3L9/Hz/88AOLnm8QFxcndgS107dvX3z99dews7ODRCJB8+bNAQDnzp2Dm5ubyOmIPhwLTlRsPXr0wIQJE7B9+3ZIJBLIZDKcOnUKY8eOZf+Jd5CZmVnoQM/ExESkNKpt0KBBGDFiBNasWQOJRILHjx/jzJkzGDt2LPsQvUHXrl0RHBys8I02FY09O4pn6tSp6NWrFx49egSZTIZdu3YhOjoaGzZswL59+8SOp5Latm2LcePG4caNG/D09IS2trbC5e3btxcpmerLy8tDSEgIYmJi0KNHDxgbG+Px48cwMTGBkZGR2PFUEovC72/evHlo06YNrK2tkZmZiSZNmuDJkyfw8fHBrFmzxI6nsti76f1NmzYNVatWxYMHD9C1a1fo6uoCADQ1NfHDDz+InI7ow7GHExVbbm4u+vTpgy1btkAQBGhpaUEqlaJHjx5Yt24dp4EqkZ6ejgkTJmDbtm1KTzvkVOOiTZo0CYGBgfK+Cbq6uhg7dix+/vlnkZOprjlz5mDBggVo27at0g+1r055J/bs+BCHDx/G7NmzcenSJchkMtSoUQNTpkxBixYtxI6mkjQ0NIq8jKedFO3evXto1aoV7t+/j+zsbHnz65EjRyIrKwvLly8XO6JK2rt3L3r16oWJEydixowZmD59ukJR+L8ZFVTYsWPHcPnyZfnrWrNmzcSOpPI2btyI5cuXIy4uDmfOnIGDgwMWLlwIJycndOjQQex4KmfDhg3o1q2bvND0n5ycHGzZsoVf4pPaY8GJPlhMTAzCw8Mhk8ng7e2NihUrih1JZQ0bNgzHjx/HjBkz8N1332Hp0qV49OgRVqxYgV9++QU9e/YUO6JKy8jIwI0bNyCTyeDh4cFvs9/i9dNdXyWRSBAbG/sJ06g+GxsbHDp0CN7e3goFp+DgYPj7++PBgwdiRyT6rHXs2BHGxsZYvXo1LC0t5c/R0NBQ9O/fH7dv3xY7ospiUZg+hWXLlmHKlCkYOXIkZs2aJW9Qv27dOqxfvx7Hjx8XO6LK0dTURHx8PKytrRXGExMTYW1tzS8gSO2x4ET0CVWoUAEbNmyAr68vTExMcPnyZbi6umLjxo3YvHkzDhw4IHZElZSamgqpVAoLCwuF8aSkJGhpafFURCoRAwcOxPPnz7Ft2zZYWFggMjISmpqa6NixIxo3bsym/29x8eJFREVFQSKRwN3dHTVr1hQ7EpUyVlZWOHXqFCpXrqxQFL579y48PDyQkZEhdkQqRY4ePYqjR4/i2bNnkMlkCpetWbNGpFSqzcPDA7Nnz5YXh/97jl67dg2+vr5ISEgQO6LK0dDQwNOnTws1o79y5QqaNm3KFaxJ7bGHExWbIAjYsWMHjh8/rvTNmMsTF5aUlCSfdWJiYiJ/E2nYsCGGDBkiZjSV9s0336Bdu3YYOnSowvi2bdvw999/s1D3Fjk5OYiLi4OLiwu0tPiyXxT27Ciehw8fonv37jh16hTMzMwA5K/2V79+fWzevBn29vbiBlRRoaGhmDdvnkKRbty4cWjUqJHY0VSWTCZT+m3/w4cPFfquEX2o6dOnY8aMGahVq5a8mTO9XVxcnNK+YLq6ukhPTxchkery9vaGRCKBRCKBn5+fwvGZVCpFXFwcWrVqJWJCopLBTx5UbCNGjMDKlSvRtGlT2NjY8M34Hfz3TayDgwM8PDywbds21KlTB3v37pV/UKPCzp07hwULFhQa9/X1xaRJk0RIpB4yMjIwfPhwrF+/HgDk/U4CAgJQtmxZNqN8jYmJCU6ePMmeHe+pX79+yM3NRVRUFCpXrgwgf+nwfv36wd/fH8HBwSInVD2bNm1C37590blzZwQEBEAQBJw+fRp+fn5Yt24dm9QXoXnz5li4cCFWrlwJIP/U4JcvX2Lq1Klo06aNyOlUl7m5udJjNIlEAj09Pbi6uqJPnz7o27evCOlU0/Lly7Fu3Tr06tVL7ChqxcnJCREREYWahx88eBAeHh4ipVJNHTt2BABERESgZcuWCm0idHR04OjoyBURqXQQiIrJ3Nxc2L9/v9gx1MqCBQuERYsWCYIgCMeOHRP09fUFHR0dQUNDQ1i4cKHI6VSXgYGBEBkZWWg8MjJS0NfXFyGReggICBBq1qwphIWFCYaGhkJMTIwgCIKwZ88eoXr16iKno9JCT09PuHz5cqHxS5cuCXp6eiIkUn1ubm7CggULCo3Pnz9fcHNzEyGRenj06JFQqVIlwd3dXdDS0hLq1asnWFpaCpUrVxaePn0qdjyVtWDBAsHS0lL49ttvhcWLFwuLFi0Svv32W8HKykqYNWuW0L9/f0FXV1dYuXKl2FFVhoWFhXDnzh2xY6idNWvWCOXKlRO2bNkiGBoaCps3bxZmzpwp/zcVtm7dOiEzM1PsGEQfDXs4UbE5OTnh4MGDcHNzEzuK2rp//z4uXrwIFxcXVKtWTew4KsvX1xeenp5YsmSJwviwYcMQGRmJsLAwkZKpNgcHB2zduhX16tVT6KVw584d1KhRA2lpaWJHVCkzZsx44+VTpkz5REnUS+XKlbFx40bUqVNHYfz8+fPo0aMH7ty5I1Iy1aWrq4vr16/D1dVVYfzOnTuoWrUqV0R8g8zMTGzevFlhFmLPnj2hr68vdjSV9dVXX6F58+YYPHiwwviKFSsQHByMnTt3YsmSJVi5ciWuXr0qUkrVMmHCBBgZGWHy5MliR1E7QUFBmDlzpnyhjXLlymHatGnw9/cXORkRiYEFJyq29evX49ChQ1izZg0P9IohKysLenp6YsdQC6dOnUKzZs1Qu3Zt+Pn5Achv5nnhwgUEBwez50kRDAwM5CvEvFpwunLlCho3bozU1FSxI6qU1/tO5ObmIi4uDlpaWnBxccHly5dFSqba9uzZg9mzZ2Pp0qWoWbMmJBIJLl68iOHDh2PChAny0waogKurK8aNG4dBgwYpjK9YsQLz5s3jamtUooyMjBAREaG0wFm9enW8fPkSMTEx8PLyYp+df40YMQIbNmyAl5cXvLy8oK2trXC5stP8SVFCQgJkMlmh1ddIkVQqRWBgILZt24b79+8jJydH4XI2DSd1xx5OVGxdu3bF5s2bYW1tDUdHx0JvxvxwVphUKsXs2bOxfPlyPH36VN5TZ/LkyXB0dOS3P0Vo0KABzpw5g19//RXbtm2Dvr4+vLy8sHr1alSsWFHseCqrdu3a2L9/P4YPHw4A8h4eQUFB8PHxETOaSgoPDy80lpaWhj59+qBTp04iJFIPffr0QUZGBurWrStvepqXlwctLS3069cP/fr1k2/LA+d8Y8aMQUBAACIiIlC/fn1IJBKcPHkS69atw6JFi8SOp9Ju3bqFkJAQpYuVcBaichYWFti7dy9GjRqlML5371756q/p6elsvP6KyMhIVK9eHQBw7do1hcvYs7RoQUFB8PX1RcWKFWFlZSV2HLUwffp0rFq1CqNHj8bkyZMxadIk3L17F3/99Rdf06hU4AwnKravv/4ax48fR5cuXZQ2DZ86dapIyVTXjBkzsH79esyYMQMDBgyQzz7Ztm0bAgMDcebMGbEjUily+vRptGrVCj179sS6deswaNAgXL9+HWfOnEFoaCiXrX9H165dw5dffom7d++KHUUlrVu37p0/gPXu3fsjp1Efu3fvxvz58xEVFQUA8lXqOnToIHIy1RUUFIQhQ4bAysoKtra2Co87iUTCL7qK8N9+a9OmDerUqQOJRILz58/jwIEDWL58Ofz9/TF//nycP38eW7duFTsuqTE3NzfcunULtra2aNKkCXx9fdGkSRO233gDFxcXLF68GG3btoWxsTEiIiLkY2fPnsWff/4pdkSiD8KCExWboaEhDh8+jIYNG4odRW24urpixYoV8PPzUzjF6ebNm/Dx8UFycrLYEVVGWloaTExM5P9+k/+2o8KuXr2KefPm4dKlS/J+JxMmTICnp6fY0dTGyZMn0a5dOz4/iUTm4OCAoUOHYsKECWJHUTunTp3Cb7/9hujoaAiCADc3NwwfPhz169cXOxqVMk+ePMHx48cRGhqKkJAQ3L59G2XKlIGvry+2bNkidjyVY2hoiKioKFSoUAF2dnbYv38/atSogdjYWHh7e7P9Aak9nlJHxWZvb88P+u/p0aNHhXooAIBMJkNubq4IiVSXubk54uPjYW1tDTMzM6UzKARBgEQigVQqFSGhevD09MT69evFjqEWFi9erPC7IAiIj4/Hxo0b0apVK5FSqT5fX1/069cPXbt2ZT8/+qiSk5PRtWtXsWOopQYNGqBBgwZix1BpnTt3xrp162BiYoLOnTu/cdtdu3Z9olTqx9bWFt27d0f79u1x8uRJbNmyBZs2bcKOHTvEjqaSypcvj/j4eFSoUAGurq4IDg5GjRo1cOHCBejq6oodj+iDseBExTZ//nyMHz8ey5cvh6Ojo9hx1EKVKlUQFhYGBwcHhfHt27cXalj8uTt27Ji8t8Tx48dFTqOemjZtim+//RZdunSBqamp2HFUUmRkJKpWrQoNDQ0EBgYqXKahoYEyZcqgd+/emDhxokgJVV/NmjUxfvx4DB8+HF9//TX8/f1Rr149sWOpHAsLC9y6dQtWVlYwNzd/42mI7HWlXNeuXREcHFxotTV6d5mZmYW+4OKXh/lMTU3lz0u+ZxbPwYMH5TObrly5gipVqqBx48bYuXMnF3gpQqdOnXD06FHUrVsXI0aMQPfu3bF69Wrcv3+/UN81InXEU+qo2MzNzZGRkYG8vDwYGBgUahrOA+bC9u7di169emHixImYMWMGpk+fjujoaGzYsAH79u1D8+bNxY6ocvLy8jBr1iz069cP9vb2YsdRKwEBAdi+fTtSUlLQpk0b9OrVC23atIGOjo7Y0VSGpqamfCadk5MTLly4wEanxSCVSrFv3z6sXbsWBw4cgKurK/r164devXrBxsZG7HgqYf369fjmm2+gq6v71r5X7HWl3Jw5c7BgwQK0bdsWnp6ehY47AgICREqm2jIyMjB+/Hhs27YNiYmJhS7nLGEqKf99UTNmzBgMGjSIhbtiOHv2LE6fPg1XV1e0b99e7DhEH4wFJyq2t52mwwNm5Q4fPozZs2cr9NSZMmUKWrRoIXY0lWVsbIyrV69yJl0xyGQyHDlyBH/++Sd2794NTU1NdOnSBT179kSTJk3Ejic6S0tLHDhwAHXr1oWmpiaePHmCMmXKiB1LrT1//hwrVqzArFmzIJVK0aZNGwQEBOCLL74QOxqpOScnpyIvk0gkiI2N/YRp1MewYcNw/PhxzJgxA9999x2WLl2KR48eYcWKFfjll1/Qs2dPsSNSKbFw4UKcOHECYWFh0NTUlDcO9/X1hbu7u9jxiEgELDgRfUJ9+vRBv3790LhxY7GjqJWOHTuiY8eO6NOnj9hR1FpWVhb27t2LWbNm4erVq/xWG8DAgQOxYcMG2NnZ4f79+yhfvjw0NTWVbssPs293/vx5rF27Fps3b4apqSn69OmD+Ph4/PHHHxgyZAjmzZsndkSVcPnyZWhra8ub9+/Zswdr166Fh4cHpk2bxlmIVKIqVKiADRs2wNfXFyYmJrh8+TJcXV2xceNGbN68GQcOHBA7osrx9vZWOgtRIpFAT08Prq6u6NOnD5o2bSpCOvVw9epVhIaG4vjx49i7dy8sLS0RHx8vdiyVtHHjRixfvhxxcXE4c+YMHBwcsHDhQjg5OXHlUlJ77OFEJYI9Ad7Nixcv0KJFC9jb26Nv377o06cPypYtK3Yslde6dWtMnDgR165dQ82aNWFoaKhwOaccv92TJ0/kjTsjIyNRu3ZtsSOphJUrV6Jz5864c+cOAgICMGDAABgbG4sdS608e/YMGzduxNq1a3H79m20a9cOW7ZsQcuWLeUf2L7++mt07NiRBad/DRo0CD/88AM8PT0RGxuLbt26oXPnzti+fTsyMjKwcOFCsSOqpNu3b6NixYpix1A7SUlJ8tlhJiYm8pYHDRs2xJAhQ8SMprJatWqFZcuWwdPTE3Xq1IEgCLh48SIiIyPRp08f3LhxA82aNcOuXbtYEFAiPDwcISEhOH78OMLCwiCTyVC+fHmxY6mkZcuWYcqUKRg5cqR8ZjAAmJmZYeHChXx8kfoTiIrp5cuXwrBhw4QyZcoIGhoahX5IuYSEBGHhwoVC9erVBS0tLaFVq1bCtm3bhJycHLGjqSyJRFLkDx9rRUtNTRXWrFkjNGvWTNDS0hIqVaokTJs2Tbh9+7bY0VRSnz59hLS0NLFjqB1tbW3Bzc1NmDt3rvDs2TOl26Smpgq+vr6fOJnqMjExEe7cuSMIgiD88ssvQosWLQRBEISTJ08K5cuXFzOaSpNIJELZsmWF7t27C8uXLxdu3rwpdiS14OnpKYSEhAiCIAjNmzcXxowZIwiCICxatEgoV66cmNFUVv/+/YUZM2YUGv/555+F/v37C4IgCFOmTBFq1qz5qaOptHbt2gnm5uaCpqamULNmTWHMmDHC3r17hdTUVLGjqSx3d3dh9+7dgiAIgpGRkRATEyMIgiBcvXpVsLS0FDEZUcngKXVUbOwJ8OHCw8OxZs0arFq1CkZGRvj2228xdOhQfoNLJUJfXx/m5ub4+uuv0bNnT85qoo8iLCyMqw+9JxMTE1y6dAkVK1ZE8+bN8eWXX2LEiBG4f/8+KleujMzMTLEjqqSnT5/i2LFj8lWwbt26BRsbG3mfGK5ep1xgYCA0NTUREBCA48ePo23btpBKpcjLy8OCBQswYsQIsSOqHFNTU1y6dAmurq4K43fu3EHNmjWRmpqKmzdvonbt2njx4oVIKVXP2LFj4evri8aNG/NMh3ekr6+PmzdvwsHBAcbGxrhy5QqcnZ1x+/ZteHl58f2A1B5PqaNi27t3r7wnQL9+/dCoUSO4urrCwcEBf/zxBwtObxEfH4/g4GAEBwdDU1MTbdq0wfXr1+Hh4YG5c+dyKVT6YHv27EGzZs2goaEhdhQqxaZOnYpdu3bBzMxMYTwtLQ0dO3bEsWPHxAmmwmrVqoWZM2eiWbNmCA0NxbJlywAAcXFxXNXvDWxsbNC9e3d0794dQP6H/5kzZ+KPP/7A9u3bWXAqwqvHE02bNsXNmzdx8eJFuLi4oFq1aiImU116enrylcJedfr0aejp6QHIX5RDV1dXjHgqi6dNvz8nJydERETAwcFBYfzgwYPw8PAQKRVRyWHBiYqNPQHeX25uLv7++2+sXbsWwcHB8PLywqhRo9CzZ09535gtW7ZgyJAhLDi95ujRowgMDERUVBQkEgnc3NwwcuRINGvWTOxoKosrH9KnEBoaipycnELjWVlZCAsLEyGR6lu4cCF69uyJv/76C5MmTZJ/qN2xYwfq168vcjrV9fLlS5w8eRIhISEIDQ1FREQE3N3dMXz4cK66+Y6ysrJQoUIFVKhQQewoKm348OEYPHgwLl26hNq1a0MikeD8+fNYtWoVfvzxRwD5qw57e3uLnFT1hIaGYt68efLjNXd3d4wbN44zYYswbtw4DBs2DFlZWRAEAefPn8fmzZsxZ84crFq1Sux4RB+Mp9RRsXl5eWHJkiVo0qQJWrRoAS8vL8ybNw+LFy/G3Llz8fDhQ7EjqhwrKyvIZDJ0794dAwYMQPXq1Qttk5ycjBo1aiAuLu7TB1RRv/32G0aNGoUuXbrAx8cHAHD27Fns2LEDCxYswPfffy9yQtVRo0YNHD16FObm5kWusvOfy5cvf8JkVNpERkYCAKpXr45jx47BwsJCfplUKsWhQ4ewYsUK3L17V6SE6icrKwuamprQ1tYWO4pK0tbWhoWFBXr16oWmTZuiYcOGMDU1FTuWypNKpZg9ezaWL1+Op0+f4tatW3B2dsbkyZPh6OgIf39/sSOqpD/++AO//fYboqOjAQCVK1fG8OHD0aNHDwD5C+b8t2od5du0aRP69u2Lzp07o0GDBhAEAadPn8bu3buxbt06+b4jRUFBQZg5cyYePHgAAChfvjymTp3K5yaVCiw4UbGxJ8D727hxI7p27cqDk/dUrlw5TJw4sVBhaenSpZg1axYeP34sUjLVM336dIwbNw4GBgaYPn36G7edOnXqJ0pFpZGGhoa8oKnsUEJfXx9LlixBv379PnU0lffgwQNIJBL5qk3nz5/Hn3/+CQ8PDwwcOFDkdKqrY8eOOHnyJDQ1NeHr6yv/cXd3FzuaSpsxYwbWr1+PGTNmYMCAAbh27RqcnZ2xbds2BAYG4syZM2JHpFLC3d0dAwcOLDRLf8GCBQgKCkJUVJRIyVRXZmYmBEGAgYEBEhISEBsbi1OnTsHDwwMtW7YUOx7RB2PBiUrM/fv32ROAPgpjY2OEh4cX6qVw+/ZteHt74+XLlyIlU11SqRQnT56El5cXzM3NxY5DpdC9e/cgCAKcnZ1x/vx5lClTRn6Zjo4OrK2toampKWJC1dWoUSMMHDgQvXr1wpMnT1C5cmVUqVIFt27dQkBAAKZMmSJ2RJUWGRmJ0NBQhIaGIiwsDBKJBL6+vtiyZYvY0VSSq6srVqxYAT8/P4WmxDdv3oSPjw+Sk5PFjqiycnJy8OzZM8hkMoVxnpKonK6uLq5fv6602XrVqlWRlZUlUjLV1aJFC3Tu3BmDBw9GSkoK3NzcoK2tjYSEBCxYsIBtSkjtsYcTfZCjR4/i6NGjSt+M16xZI1IqKm3at2+P3bt3Y9y4cQrje/bsQbt27URKpdo0NTXRsmVLREVFseBEH8V/DU5ff+0vStu2bbFq1SrY2dl9zFhq4dq1a6hTpw4AYNu2bahatSpOnTqF4OBgDB48mAWnt/Dy8oJUKkVubi6ys7Nx6NAh7Nq1S+xYKuvRo0eFCgBA/nM3NzdXhESq7/bt2+jXrx9Onz6tMC4IAiQSCaRSqUjJVJu9vT2OHj1a6PF29OhR2Nvbi5RKtV2+fBmBgYEA8vv42djYIDw8HDt37sSUKVNYcCK1x4ITFdv06dMxY8YM1KpVC3Z2dm/sFUP0Idzd3TFr1iyEhIQo9HA6deoUxowZg8WLF8u3DQgIECumyvH09ERsbKy8uT+RmE6cOMHlnf+Vm5srX93qyJEjaN++PQDAzc0N8fHxYkZTaYGBgQgJCUFYWBjS0tJQvXp1+Pr6YtCgQWjcuLHY8VRWlSpVEBYWVmgVrO3bt7PpdRH69OkDLS0t7Nu3j8e472HMmDEICAhAREQE6tevD4lEgpMnT2LdunVYtGiR2PFUUkZGhnzhoODgYHTu3BkaGhqoV68e7t27J3I6og/HU+qo2Ozs7DB37lz06tVL7ChUyr1rwUQikSA2NvYjp1EfwcHBmDBhAn7++WfUrFkThoaGCpebmJiIlIw+R6+eyvO5q1u3Lpo2bYq2bduiRYsWOHv2LKpVq4azZ8+iS5cuXHSjCLVq1ZL3bWrcuDFfw97R3r170atXL0ycOBEzZszA9OnTER0djQ0bNmDfvn1o3ry52BFVjqGhIS5dugQ3Nzexo6id3bt3Y/78+fJ+Tf+tUtehQweRk6kmLy8v9O/fH506dULVqlVx6NAh+Pj44NKlS2jbti2ePHkidkSiD8KCExWbpaUlzp8/DxcXF7GjEJESGhoa8n+/+u0sTwkgMbDgVCAkJASdOnVCWloaevfuLT8F/ccff8TNmzd5etgbpKSkYPXq1fIl1z08PNCvXz+uVvcWhw8fxuzZs3Hp0iXIZDLUqFEDU6ZMQYsWLcSOppJq166NwMBANGzYUOwoVMrt2LEDPXr0gFQqhZ+fH4KDgwEAc+bMwYkTJ3Dw4EGRExJ9GBacqNgmTJgAIyMjTJ48WewoRADyZ+xERETwA+2/QkND33h5kyZNPlESIhacXieVSpGWlqbQY+3u3bswMDCAtbW1iMlU16VLl9CyZUvo6emhTp06EAQBFy9eRGZmJoKDg1GjRg2xI1IpcezYMfz000+YPXs2PD09oa2trXA5Z9e92cWLF+VFYXd3d9SsWVPsSCrtyZMniI+PR7Vq1eRfFp4/fx4mJiacZUdqjwUnKrYRI0Zgw4YN8PLygpeXV6E34wULFoiUjD5X/EBLpLr4/KQP1ahRI7i6uiIoKAhaWvltSPPy8tC/f3/ExsbixIkTIiek0oIzhIvn4cOH6N69O06dOgUzMzMA+bMS69evj82bN7NxONFniE3DqdgiIyNRvXp1APkr7ryKzRWJxBEZGfnO23p5eX3EJET0qho1auDo0aMwNzeHt7f3G98nL1++/AmTqY+LFy8qFJsAQEtLC+PHj0etWrVETKZ6zM3N3/lYLCkp6SOnUT/Hjx8XO4Ja6tevH3JzcxEVFYXKlSsDAKKjo9GvXz/4+/vLTxcjos8HC05UbHwzJlI91atXh0QikX8L+yb8hpY+VG5uLgYOHIjJkye/debSjz/+CAsLi0+UTPV06NBBvjJdx44dxQ2jpkxMTHD//v1Cp5g8ePBAvsoT5Vu4cKHYEdRakyZNEBYWhhUrViAmJgY7duxAuXLlsHHjRq78+gZhYWE4ffq0vNgEAJUrV8aSJUvQoEEDEZMRkVhYcCIiKkXi4uLk/w4PD8fYsWMxbtw4+Pj4AADOnDmD+fPnY+7cuWJFpFJEW1sbu3fvfqdefhMnTvwEiVTX1KlTlf6b3l23bt3g7++PefPmKSy5Pm7cOHTv3l3seCqld+/eYkdQazt37kSvXr3Qs2dPhIeHIzs7GwDw4sULzJ49GwcOHBA5oWqqUKECcnNzC43n5eWhXLlyIiQiIrGxhxMRlRpsGq6oTp06mDZtGtq0aaMwfuDAAUyePBmXLl0SKRmVJn379oWnpydGjx4tdhS19PLlS8hkMoUxNiRWLicnB+PGjcPy5cuRl5cHIL/oOWTIEPzyyy/yGWQEpKWlyR9HaWlpb9yWj7fCvL29MWrUKHz33XcK/eciIiLQqlUrLlVfhD179mD27NlYunQpatasCYlEgosXL2L48OGYMGECZ3cSfYZYcCKiUoNNiRXp6+vj8uXLcHd3VxiPiopCjRo1kJmZKVIyKk1mzZqFefPmwc/PDzVr1oShoaHC5QEBASIlU11xcXH4/vvvERISgqysLPk4GxK/m4yMDMTExEAQBLi6usLAwEDsSCpHU1MT8fHxsLa2hoaGhtJTrPl4K5qBgQFu3LgBR0dHhWOL2NhYeHh4KDxvqYC5uTkyMjKQl5en0NhfS0ur0HsDe4cRfR54Sh0RlRoHDx7klO1XuLu7Y+bMmVi9ejX09PQAANnZ2Zg5c2ahIhRRca1atQpmZma4dOlSoVlzEomEBSclevbsCQBYs2YNbGxsuNDGezIwMICnp6fYMVTasWPH5D3T2HPz/dnZ2eHOnTtwdHRUGD958iS/1HoD9g4jotex4EREKq+oU3UkEgn09PTg6uqKDh06oGHDhp84mWpbvnw52rVrB3t7e1SrVg0AcOXKFUgkEuzbt0/kdFRavNo3jN5NZGQkLl26pNBYl6gkNWnSROHfWVlZiIyMxLNnzwqdwkmFDRo0CCNGjMCaNWsgkUjw+PFjnDlzBmPHjsWUKVPEjqey3rV32C+//IKUlBSYmZl93EBEJDqeUkdEKq9p06a4fPkypFIpKleuDEEQcPv2bWhqasLNzQ3R0dHy5rEeHh5ix1UpGRkZ2LRpE27evAlBEODh4YEePXoUmtpO9KFycnIQFxcHFxcXhWXrqbCmTZti0qRJaNasmdhR6DNw6NAhfPfdd0hISCh0GU+pK9qkSZMQGBgoP31OV1cXY8eOxc8//yxyMvXHnptEnw8WnIhI5S1cuBBhYWFYu3atQhNUf39/NGzYEAMGDECPHj2QmZmJw4cPi5xW/bRt2xarVq2CnZ2d2FFIDWVkZGD48OFYv349AODWrVtwdnZGQEAAypYtix9++EHkhKonJiYGgwcPxrfffouqVatCW1tb4XIvLy+RklFp5OrqipYtW2LKlCmwsbERO45aycjIwI0bNyCTyeDh4QEjIyOxI5UK7LlJ9PlgwYmIVF65cuXwzz//FJq9dP36dbRo0QKPHj3C5cuX0aJFC6Xf4NKb8cCPPsSIESNw6tQpLFy4EK1atUJkZCScnZ3x999/Y+rUqQgPDxc7oso5e/YsevTogbt378rHJBIJmzjTR2FiYoLw8HC4uLiIHYUIAI87iD4nnPNORCovNTUVz549K1Rwev78uXy5ZzMzM+Tk5IgRj+iz9tdff2Hr1q2oV6+eQvNrDw8PxMTEiJhMdfXr1w/e3t7YvHkzm4bTR9elSxeEhISw4ERERJ8cC05EpPI6dOiAfv36Yf78+ahduzYkEgnOnz+PsWPHomPHjgCA8+fPo1KlSuIGJfoMPX/+HNbW1oXG09PTWUgpwr179/D333/D1dVV7Cj0Gfjtt9/QtWtXhIWFwdPTs9ApnFxJkoiIPhYWnIhI5a1YsQKjRo3CN998g7y8PACAlpYWevfujcDAQACAm5sbVq1aJWZMos9S7dq1sX//fgwfPhwA5EWmoKAg+Pj4iBlNZX3xxRe4cuUKC070Sfz55584fPgw9PX1ERISolAIlkgkLDgREdFHw4ITEak8IyMjBAUFITAwELGxsRAEAS4uLgrNO6tXry5eQKLP2Jw5c9CqVSvcuHEDeXl5WLRoEa5fv44zZ84gNDRU7HgqqV27dhg1ahSuXr2qdMZJ+/btRUpGpdFPP/2EGTNm4IcffoCGhobYcYjQqFEj6Ovrix2DiD4BNg0nIvrMsXknfairV69i3rx5uHTpEmQyGWrUqIEJEybA09NT7Ggq6U0f+tk0nEqahYUFLly4wB5O9NGtXr0a/v7+hcbz8vIwefJkzJkzR4RURCQmFpyISOWlp6fjl19+wdGjR/Hs2TPIZDKFy2NjY0VKVjrMmTMHQ4YMgZmZmdhRiIiohI0aNQplypTBjz/+KHYUKuXMzMzg5+eHoKAgWFhYAABu3ryJHj16IDU1lQtJEH2GeEodEam8/v37IzQ0FL169YKdnR0bEb+HR48e4dSpU0oLdf/17Zg4caIY0UiN/bc65LswMTH5iElKj5SUFBZ96aOQSqWYO3cuDh8+DC8vr0KncC5YsECkZFTahIeHo1evXvD09MS6detw69YtjBs3Dl26dMHSpUvFjkdEIuAMJyJSeWZmZti/fz8aNGggdhS1snbtWgwePBg6OjqwtLQs1CiWM8OouDQ0NN5a+BUEgaeHFeF///sfHB0d0a1bNwBA165dsXPnTtjZ2eHAgQOoVq2ayAmpNGnatGmRl0kkEhw7duwTpqHSTiaTYdSoUfjtt9+gqamJDRs24JtvvhE7FhGJhAUnIlJ5Tk5OOHDgANzd3cWOolbs7e0xePBgTJw4kY1iqUS9TzPwJk2afMQk6snZ2RmbNm1C/fr18c8//+Drr7/G1q1bsW3bNty/fx/BwcFiRyQiKpa///4b/fv3R+XKlREdHQ1PT09s3LgRZcuWFTsaEYmABSciUnmbNm3Cnj17sH79ehgYGIgdR21YWlri/PnzbBRLpGL09fVx69Yt2NvbY8SIEcjKysKKFStw69Yt1K1bF8nJyWJHJCJ6b4MGDcL69esxc+ZMjBkzBk+fPkW/fv1w7tw5LFu2DF9//bXYEYnoE2PBiYhUnre3N2JiYiAIAhwdHQv1n7h8+bJIyVTb+PHjYWFhgR9++EHsKFTKREZGvvO2Xl5eHzGJeipbtix27NiB+vXro3Llypg5cya6du2K6Oho1K5d+716ZBERqYqqVavijz/+KHRa8NKlSzFhwgS8fPlSpGREJBYWnIhI5U2fPv2Nl0+dOvUTJVEvUqkUX375JTIzM+Hp6clGsVRi/uvh9LZDCPZwUu7777/Hvn37ULFiRYSHh+Pu3bswMjLC1q1b8b///Y9FdCJSS9nZ2dDV1VV6WXR0NCpXrvyJExGR2LhKHRGpPBaUimf27Nk4fPiw/ADv9abhRMUVFxcndgS1FhgYCEdHRzx48ABz586FkZERACA+Ph5Dhw4VOR0RUfEUVWwCwGIT0WeKM5yIiEopc3NzBAYGok+fPmJHISIios/Ajh075Asg5OTkKFzG2ZtEnx/OcCIilWRhYYFbt27BysoK5ubmb5yRk5SU9AmTqQ9dXV00aNBA7Bj0Gdi4cSOWL1+OuLg4nDlzBg4ODli4cCGcnJzQoUMHseOppFu3biEkJATPnj2DTCZTuGzKlCkipSIiKr7Fixdj0qRJ6N27N/bs2YO+ffsiJiYGFy5cwLBhw8SOR0QiYMGJiFRSYGAgjI2NAQALFy4UN4yaGjFiBJYsWYLFixeLHYVKsWXLlmHKlCkYOXIkZs2aJe/ZZGZmhoULF7LgpERQUBCGDBkCKysr2NraFjrdlQUnIlJHv//+O1auXInu3btj/fr1GD9+PJydnTFlyhR+OUj0meIpdUREpVSnTp1w7NgxWFpaokqVKoWahu/atUukZFSaeHh4YPbs2ejYsSOMjY1x5coVODs749q1a/D19UVCQoLYEVWOg4MDhg4digkTJogdhYioxBgYGCAqKgoODg6wtrbGP//8g2rVquH27duoV68eEhMTxY5IRJ8YZzgRkUp6n2XBTUxMPmIS9WVmZobOnTsrvYxNw6mkxMXFwdvbu9C4rq4u0tPTRUik+pKTk9G1a1exYxARlShbW1skJibCwcEBDg4OOHv2LKpVq4a4uLi3rmpKRKUTC05EpJLMzMzeWhQRBIHLrr+Bn58fvv32W6WXjRs37hOnodLKyckJERERcHBwUBg/ePAgPDw8REql2rp27Yrg4GAMHjxY7ChERCXmiy++wN69e1GjRg34+/tj1KhR2LFjBy5evFjkF2BEVLqx4EREKun48eNiR1B733//PczMzPDll18qjI8ePRqbN2/Gr7/+KlIyKk3GjRuHYcOGISsrC4Ig4Pz589i8eTPmzJmDVatWiR1PJbm6umLy5Mk4e/YsPD09C53uGhAQIFIyIqLiW7lypXwRhMGDB8PS0hJhYWFo164dhgwZInI6IhIDezgREZVShw4dwjfffIO///4bjRs3BgAMHz4cO3fuxLFjx+Dm5iZyQiotgoKCMHPmTDx48AAAUL58eUydOhX+/v4iJ1NNTk5ORV4mkUgQGxv7CdMQEZWcrKwsREZGFlqBUyKRoF27diImIyIxsOBERCopMjLynbf18vL6iEnU25YtWzB06FAEBwdjzZo12LNnD44fP45KlSqJHY1KiczMTAiCAAMDAyQkJCA2NhanTp2Ch4cHWrZsKXY8IiL6RA4dOoRevXopbQ7OFghEnycWnIhIJWloaEAikby1ySQPYN5u2bJlGDVqFMqUKYPjx4/D1dVV7EhUirRo0QKdO3fG4MGDkZKSAjc3N2hrayMhIQELFizgaRRERJ8JV1dXtGzZElOmTIGNjY3YcYhIBbDgREQq6d69e++87evNij9no0ePVjq+Y8cOeHt7w8XFRT62YMGCTxWLSjErKyuEhoaiSpUqWLVqFZYsWYLw8HDs3LkTU6ZMQVRUlNgRVdLDhw/x999/4/79+8jJyVG4jM9NIlJHJiYmCA8PVzjWIKLPG5uGE5FKYhGpeMLDw5WOu7i4IC0tTX7521YAJHpXGRkZMDY2BgAEBwejc+fO0NDQQL169d6rcPw5OXr0KNq3bw8nJydER0ejatWquHv3LgRBQI0aNcSOR0RULF26dEFISAgLTkQkxxlORKQWNm7ciOXLlyMuLg5nzpyBg4MDFi5cCCcnJ3To0EHseESfLS8vL/Tv3x+dOnVC1apVcejQIfj4+ODSpUto27Ytnjx5InZElVOnTh20atUKM2bMgLGxMa5cuQJra2v07NkTrVq14mmIRKSWMjIy0LVrV5QpU4YrcBIRABaciEgNLFu2DFOmTMHIkSMxa9YsXLt2Dc7Ozli3bh3Wr1+P48ePix2R6LO1Y8cO9OjRA1KpFH5+fggODgYAzJkzBydOnMDBgwdFTqh6jI2NERERARcXF5ibm+PkyZOoUqUKrly5gg4dOuDu3btiRyQiem+rVq3C4MGDoa+vD0tLS4XZ1FyBk+jzpCF2ACKit1myZAmCgoIwadIkaGpqysdr1aqFq1evipiMiLp06YL79+/j4sWLOHTokHzcz88PgYGBIiZTXYaGhsjOzgYAlC1bFjExMfLLEhISxIpFRPRBfvrpJ8yYMQOpqam4e/cu4uLi5D8sNhF9ntjDiYhUXlxcHLy9vQuN6+rqIj09XYRERPQqW1tb2NraKozVqVNHpDSqr169ejh16hQ8PDzQtm1bjBkzBlevXsWuXbtQr149seMRERVLTk4OunXrBg0Nzmkgonx8NSAilefk5ISIiIhC4wcPHoSHh8enD0RE9AEWLFiAunXrAgCmTZuG5s2bY+vWrXBwcMDq1atFTkdEVDy9e/fG1q1bxY5BRCqEM5yISOWNGzcOw4YNQ1ZWFgRBwPnz57F582bMmTMHq1atEjseEdE7k0qlePDgAby8vAAABgYG+P3330VORUT04aRSKebOnYvDhw/Dy8urUNPwBQsWiJSMiMTCpuFEpBaCgoIwc+ZMPHjwAABQvnx5TJ06Ff7+/iInIyJ6P3p6eoiKioKTk5PYUYiISkzTpk2LvEwikeDYsWOfMA0RqQIWnIhI5WVmZkIQBBgYGCAhIQGxsbHy/ictW7YUOx4R0XupXbs2fvnlF/j5+YkdhYiIiOijYcGJiFReixYt0LlzZwwePBgpKSlwc3ODtrY2EhISsGDBAgwZMkTsiERE7yw4OBgTJkzAzz//jJo1a8LQ0FDhchMTE5GSEREREZUcFpyISOVZWVkhNDQUVapUwapVq7BkyRKEh4dj586dmDJlCqKiosSOSET0zl5dwUkikcj/LQgCJBIJpFKpGLGIiIiIShSbhhORysvIyICxsTGA/JkBnTt3hoaGBurVq4d79+6JnI6I6P2sXbsW9vb20NTUVBiXyWS4f/++SKmIiIiIShZnOBGRyvPy8kL//v3RqVMnVK1aFYcOHYKPjw8uXbqEtm3b4smTJ2JHJCJ6Z5qamoiPj4e1tbXCeGJiIqytrTnDiYiIiEoFjbdvQkQkrilTpmDs2LFwdHRE3bp14ePjAyB/tpO3t7fI6YiI3s9/p8697uXLl9DT0xMhEREREVHJ4wwnIlILT548QXx8PKpVqybvf3L+/HmYmJjAzc1N5HRERG83evRoAMCiRYswYMAAGBgYyC+TSqU4d+4cNDU1cerUKbEiEhEREZUY9nAiIrVga2sLW1tbhbE6deqIlIaI6P2Fh4cDyJ/hdPXqVejo6Mgv09HRQbVq1TB27Fix4hERERGVKM5wIiIiIvqE+vbti0WLFsHExETsKEREREQfDQtORERERERERERUotg0nIiIiIiIiIiIShQLTkREREREREREVKJYcCIiIiIiIiIiohLFghMRERERERF/BQSkAAAAL0lEQVQREZUoFpyIiIiIiIiIiKhEseBEREREREREREQligUnIiIiIiIiIiIqUf8HKPJaJTqdHHoAAAAASUVORK5CYII=",
      "text/plain": [
       "<Figure size 1500x800 with 2 Axes>"
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    }
   ],
   "source": [
    "plt.figure(figsize = (15,8))\n",
    "sns.heatmap(df.corr(), annot=True, cmap=\"coolwarm\")\n",
    "\n",
    "# Show plot\n",
    "plt.title(\"Correlation Matrix\")\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "Selecting Features\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 74,
   "metadata": {},
   "outputs": [],
   "source": [
    "#features-selection\n",
    "selected_features = ['year', 'max_power', 'engine', 'owner', 'fuel','transmission']\n",
    "X = df[selected_features]\n",
    "y = df['selling_price']\n"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "Model Splitting\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 75,
   "metadata": {},
   "outputs": [],
   "source": [
    "#Model Splitting\n",
    "from sklearn.model_selection import train_test_split\n",
    "\n",
    "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size = 0.3, random_state = 42)"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "Checking null values\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 76,
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "year              0\n",
       "max_power       149\n",
       "engine          154\n",
       "owner             0\n",
       "fuel              0\n",
       "transmission      0\n",
       "dtype: int64"
      ]
     },
     "execution_count": 76,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "X_train[['year','max_power','engine','owner','fuel','transmission']].isna().sum()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 77,
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "year             0\n",
       "max_power       59\n",
       "engine          60\n",
       "owner            0\n",
       "fuel             0\n",
       "transmission     0\n",
       "dtype: int64"
      ]
     },
     "execution_count": 77,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "X_test[['year','max_power','engine','owner','fuel','transmission']].isna().sum()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 78,
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "np.int64(0)"
      ]
     },
     "execution_count": 78,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "y_train.isna().sum()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 79,
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "np.int64(0)"
      ]
     },
     "execution_count": 79,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "y_test.isna().sum()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "Filling Missing Values\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 80,
   "metadata": {},
   "outputs": [],
   "source": [
    "#For training set\n",
    "X_train['max_power'].fillna(X_train['max_power'].median(), inplace=True)\n",
    "X_train['engine'].fillna(X_train['engine'].median(), inplace=True)\n",
    "\n",
    "# For testing set\n",
    "X_test['max_power'].fillna(X_test['max_power'].median(), inplace=True)\n",
    "X_test['engine'].fillna(X_test['engine'].median(), inplace=True)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 81,
   "metadata": {},
   "outputs": [],
   "source": [
    "y_train_rows_with_na = y_train.isna()\n",
    "y_train = y_train[~y_train_rows_with_na]\n",
    "X_train = X_train[~y_train_rows_with_na]\n",
    "\n",
    "y_test_rows_with_na = y_test.isna()\n",
    "X_test = X_test[~y_test_rows_with_na]\n",
    "y_test = y_test[~y_test_rows_with_na]"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "Checking Missing Values again\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 82,
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "engine       0\n",
       "max_power    0\n",
       "dtype: int64"
      ]
     },
     "execution_count": 82,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "X_train[['engine', 'max_power']].isna().sum()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 83,
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "engine       0\n",
       "max_power    0\n",
       "dtype: int64"
      ]
     },
     "execution_count": 83,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "X_test[['engine', 'max_power']].isna().sum()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 84,
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "(np.int64(0), np.int64(0))"
      ]
     },
     "execution_count": 84,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "y_train.isna().sum(), y_test.isna().sum()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "# Scaling\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 85,
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Scaler saved successfully as 'scaler.pkl'\n"
     ]
    }
   ],
   "source": [
    "from sklearn.preprocessing import StandardScaler\n",
    "import pickle\n",
    "\n",
    "# feature scaling helps improve reach convergence faster\n",
    "scaler = StandardScaler()\n",
    "X_train_scaled = scaler.fit_transform(X_train)\n",
    "X_test_scaled = scaler.transform(X_test)\n",
    "with open('scaler.pkl', 'wb') as file:\n",
    "    pickle.dump(scaler, file)\n",
    "\n",
    "print(\"Scaler saved successfully as 'scaler.pkl'\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 86,
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Shape of X_train:  (5619, 6)\n",
      "Shape of X_test:  (2409, 6)\n",
      "Shape of y_train:  (5619,)\n",
      "Shape of y_test:  (2409,)\n"
     ]
    }
   ],
   "source": [
    "print(\"Shape of X_train: \", X_train.shape)\n",
    "print(\"Shape of X_test: \", X_test.shape)\n",
    "print(\"Shape of y_train: \", y_train.shape)\n",
    "print(\"Shape of y_test: \", y_test.shape)"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "# Algorithm Implementations"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## Linear Regression"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": [
    "from sklearn.model_selection import KFold\n",
    "\n",
    "class LinearRegression:\n",
    "    def __init__(self, regularization, lr=0.001, method='batch', num_epochs=50, batch_size=50,\n",
    "                 cv=KFold(n_splits=3), init_method=\"zero\", use_momentum=False, momentum=0.9):\n",
    "        self.lr = lr\n",
    "        self.num_epochs = num_epochs\n",
    "        self.batch_size = batch_size\n",
    "        self.method = method  # 'sto', 'mini', or 'batch'\n",
    "        self.cv = cv\n",
    "        self.regularization = regularization\n",
    "        self.init_method = init_method  # \"zero\" or \"xavier\"\n",
    "        self.use_momentum = use_momentum\n",
    "        self.momentum = momentum\n",
    "        self.prev_step = 0  # for momentum\n",
    "        self.kfold_scores = []  # to store cv results\n",
    "\n",
    "    # Xavier initialization\n",
    "    def initialize_weights(self, n_features):\n",
    "        if self.init_method == \"zero\":\n",
    "            return np.zeros(n_features)\n",
    "        elif self.init_method == \"xavier\":\n",
    "            lower, upper = -(1.0/np.sqrt(n_features)), (1.0/np.sqrt(n_features))\n",
    "            return np.random.uniform(lower, upper, size=n_features)\n",
    "        else:\n",
    "            raise ValueError(\"Invalid initialization method.\")\n",
    "\n",
    "    # MSE function\n",
    "    def mse(self, y_true, y_pred):\n",
    "        y_true = np.array(y_true).reshape(-1)\n",
    "        y_pred = np.array(y_pred).reshape(-1)\n",
    "        return np.mean((y_pred - y_true)**2)\n",
    "\n",
    "    # R2 score\n",
    "    def r2_score(self, y_true, y_pred):\n",
    "        ss_total = np.sum((y_true - np.mean(y_true)) ** 2)\n",
    "        ss_residual = np.sum((y_true - y_pred) ** 2)\n",
    "        return 1 - (ss_residual / ss_total)\n",
    "\n",
    "    def predict(self, X):\n",
    "        return X @ self.theta\n",
    "\n",
    "    def _train(self, X, y):\n",
    "        # Compute prediction and gradient\n",
    "        yhat = self.predict(X)\n",
    "        m = X.shape[0]\n",
    "        grad = (1/m) * (X.T @ (yhat - y))\n",
    "        if self.regularization:\n",
    "            grad += self.regularization.derivation(self.theta)\n",
    "        # Update with learning rate and (optional) momentum\n",
    "        step = self.lr * grad\n",
    "        if self.use_momentum:\n",
    "            step += self.momentum * self.prev_step\n",
    "            self.prev_step = step\n",
    "        self.theta = self.theta - step\n",
    "        return self.mse(y, yhat)\n",
    "\n",
    "    def fit(self, X_train, y_train):\n",
    "        X_train = np.array(X_train)\n",
    "        y_train = np.array(y_train)\n",
    "        self.kfold_scores = []  # reset cv scores\n",
    "\n",
    "        # Cross-validation loop\n",
    "        for fold, (train_idx, val_idx) in enumerate(self.cv.split(X_train)):\n",
    "            X_cv_train, y_cv_train = X_train[train_idx], y_train[train_idx]\n",
    "            X_cv_val, y_cv_val = X_train[val_idx], y_train[val_idx]\n",
    "\n",
    "            # Reset previous momentum and early-stopping tracking per fold\n",
    "            self.prev_step = 0\n",
    "            self.val_loss_old = np.inf\n",
    "\n",
    "            # Initialize weights for this fold\n",
    "            self.theta = self.initialize_weights(X_cv_train.shape[1])\n",
    "\n",
    "            # For logging per-fold, you could also start a nested mlflow run if desired.\n",
    "            for epoch in range(self.num_epochs):\n",
    "                # Shuffle (make sure to shuffle both X and y together)\n",
    "                perm = np.random.permutation(X_cv_train.shape[0])\n",
    "                X_cv_train = X_cv_train[perm]\n",
    "                y_cv_train = y_cv_train[perm]\n",
    "\n",
    "                # Choose gradient descent method\n",
    "                if self.method == 'sto':\n",
    "                    # Stochastic: update for each sample\n",
    "                    for i in range(X_cv_train.shape[0]):\n",
    "                        X_batch = X_cv_train[i].reshape(1, -1)\n",
    "                        y_batch = np.array([y_cv_train[i]])\n",
    "                        train_loss = self._train(X_batch, y_batch)\n",
    "                elif self.method == 'mini':\n",
    "                    # Mini-batch: update in batches of self.batch_size\n",
    "                    for i in range(0, X_cv_train.shape[0], self.batch_size):\n",
    "                        X_batch = X_cv_train[i:i+self.batch_size]\n",
    "                        y_batch = y_cv_train[i:i+self.batch_size]\n",
    "                        train_loss = self._train(X_batch, y_batch)\n",
    "                else:\n",
    "                    # Batch: update once per epoch using all training data\n",
    "                    train_loss = self._train(X_cv_train, y_cv_train)\n",
    "\n",
    "                # Validate on the fold's validation set\n",
    "                y_val_pred = self.predict(X_cv_val)\n",
    "                val_loss = self.mse(y_cv_val, y_val_pred)\n",
    "                # Early stopping if validation loss is not changing significantly\n",
    "                if np.allclose(val_loss, self.val_loss_old, atol=1e-6):\n",
    "                    break\n",
    "                self.val_loss_old = val_loss\n",
    "\n",
    "            self.kfold_scores.append({\n",
    "                \"mse\": val_loss,\n",
    "                \"r2\": self.r2_score(y_cv_val, self.predict(X_cv_val))\n",
    "            })\n",
    "\n",
    "    def plot_feature_importance(self, feature_names):\n",
    "        if len(self.theta) != len(feature_names):\n",
    "            raise ValueError(\"Feature names must match the number of coefficients.\")\n",
    "        # Skip bias term if present (assumes first coefficient is bias)\n",
    "        coef = self.theta.copy()\n",
    "        if len(coef) == len(feature_names) + 1:\n",
    "            coef = coef[1:]\n",
    "        # Get absolute importance and sort indices\n",
    "        abs_coef = np.abs(coef)\n",
    "        sorted_idx = np.argsort(abs_coef)[::-1]\n",
    "        plt.figure(figsize=(10, 5))\n",
    "        plt.barh([feature_names[i] for i in sorted_idx], abs_coef[sorted_idx], color='blue')\n",
    "        plt.xlabel(\"Absolute Coefficient Value\")\n",
    "        plt.ylabel(\"Feature\")\n",
    "        plt.title(\"Feature Importance\")\n",
    "        plt.gca().invert_yaxis()\n",
    "        plt.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "### Lasso, Ridge, & Normal Penalty\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 88,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Penalty class\n",
    "class LassoPenalty:\n",
    "    \n",
    "    def __init__(self, l):\n",
    "        self.l = l # lambda value\n",
    "        \n",
    "    def __call__(self, theta): #__call__ allows us to call class as method\n",
    "        return self.l * np.sum(np.abs(theta))\n",
    "        \n",
    "    def derivation(self, theta):\n",
    "        return self.l * np.sign(theta)\n",
    "    \n",
    "class RidgePenalty:\n",
    "    \n",
    "    def __init__(self, l):\n",
    "        self.l = l\n",
    "        \n",
    "    def __call__(self, theta): #__call__ allows us to call class as method\n",
    "        return self.l * np.sum(np.square(theta))\n",
    "        \n",
    "    def derivation(self, theta):\n",
    "        return self.l * 2 * theta\n",
    "    \n",
    "class NormalPenalty:\n",
    "    \"\"\"No regularization (default linear regression).\"\"\"\n",
    "    def derivation(self, theta):\n",
    "        return 0  # No penalty\n",
    "\n",
    "# Penalty functions\n",
    "      \n",
    "class Lasso(LinearRegression):\n",
    "    \n",
    "    def __init__(self, method, lr, l):\n",
    "        self.regularization = LassoPenalty(l)\n",
    "        super().__init__(self.regularization, lr, method)\n",
    "        \n",
    "class Ridge(LinearRegression):\n",
    "    \n",
    "    def __init__(self, method, lr, l):\n",
    "        self.regularization = RidgePenalty(l)\n",
    "        super().__init__(self.regularization, lr, method)\n",
    "\n",
    "class Normal(LinearRegression):\n",
    "    \"\"\"Standard Linear Regression without L1/L2 penalty.\"\"\"\n",
    "    def __init__(self, method, lr):\n",
    "        self.regularization = NormalPenalty()\n",
    "        super().__init__(self.regularization, lr, method)\n"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "# Training Data\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Run Polynomial_lr_0.01_sto_mom_True_init_zero - Fold 0: MSE = inf, R2 = -inf\n",
      "Run Polynomial_lr_0.01_sto_mom_True_init_zero - Fold 1: MSE = inf, R2 = -inf\n",
      "Run Polynomial_lr_0.01_sto_mom_True_init_zero - Fold 2: MSE = inf, R2 = -inf\n",
      "Run Polynomial_lr_0.01_sto_mom_True_init_zero - Fold 3: MSE = inf, R2 = -inf\n",
      "Run Polynomial_lr_0.01_sto_mom_True_init_zero - Fold 4: MSE = inf, R2 = -inf\n",
      "Run Polynomial_lr_0.01_sto_mom_True_init_zero - Average CV MSE: inf, Average CV R2: -inf\n",
      "Completed run: Polynomial_lr_0.01_sto_mom_True_init_zero => CV R2: -inf\n",
      "🏃 View run Polynomial_lr_0.01_sto_mom_True_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/ba24faf2ec34430f9083fd850707f832\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Polynomial_lr_0.01_sto_mom_True_init_xavier - Fold 0: MSE = inf, R2 = -inf\n",
      "Run Polynomial_lr_0.01_sto_mom_True_init_xavier - Fold 1: MSE = inf, R2 = -inf\n",
      "Run Polynomial_lr_0.01_sto_mom_True_init_xavier - Fold 2: MSE = inf, R2 = -inf\n",
      "Run Polynomial_lr_0.01_sto_mom_True_init_xavier - Fold 3: MSE = inf, R2 = -inf\n",
      "Run Polynomial_lr_0.01_sto_mom_True_init_xavier - Fold 4: MSE = inf, R2 = -inf\n",
      "Run Polynomial_lr_0.01_sto_mom_True_init_xavier - Average CV MSE: inf, Average CV R2: -inf\n",
      "Completed run: Polynomial_lr_0.01_sto_mom_True_init_xavier => CV R2: -inf\n",
      "🏃 View run Polynomial_lr_0.01_sto_mom_True_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/53d7ebe5d943437ba53132f8ed59ec78\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Polynomial_lr_0.01_sto_mom_False_init_zero - Fold 0: MSE = inf, R2 = -inf\n",
      "Run Polynomial_lr_0.01_sto_mom_False_init_zero - Fold 1: MSE = inf, R2 = -inf\n",
      "Run Polynomial_lr_0.01_sto_mom_False_init_zero - Fold 2: MSE = inf, R2 = -inf\n",
      "Run Polynomial_lr_0.01_sto_mom_False_init_zero - Fold 3: MSE = inf, R2 = -inf\n",
      "Run Polynomial_lr_0.01_sto_mom_False_init_zero - Fold 4: MSE = inf, R2 = -inf\n",
      "Run Polynomial_lr_0.01_sto_mom_False_init_zero - Average CV MSE: inf, Average CV R2: -inf\n",
      "Completed run: Polynomial_lr_0.01_sto_mom_False_init_zero => CV R2: -inf\n",
      "🏃 View run Polynomial_lr_0.01_sto_mom_False_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/3b64fcb786af4adeaaf63b3666e0addd\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Polynomial_lr_0.01_sto_mom_False_init_xavier - Fold 0: MSE = inf, R2 = -inf\n",
      "Run Polynomial_lr_0.01_sto_mom_False_init_xavier - Fold 1: MSE = inf, R2 = -inf\n",
      "Run Polynomial_lr_0.01_sto_mom_False_init_xavier - Fold 2: MSE = inf, R2 = -inf\n",
      "Run Polynomial_lr_0.01_sto_mom_False_init_xavier - Fold 3: MSE = inf, R2 = -inf\n",
      "Run Polynomial_lr_0.01_sto_mom_False_init_xavier - Fold 4: MSE = inf, R2 = -inf\n",
      "Run Polynomial_lr_0.01_sto_mom_False_init_xavier - Average CV MSE: inf, Average CV R2: -inf\n",
      "Completed run: Polynomial_lr_0.01_sto_mom_False_init_xavier => CV R2: -inf\n",
      "🏃 View run Polynomial_lr_0.01_sto_mom_False_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/ed3ccb2d4bdb497a9bea698d8dbf125c\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Polynomial_lr_0.01_mini_mom_True_init_zero - Fold 0: MSE = 0.1072, R2 = 0.8448\n",
      "Run Polynomial_lr_0.01_mini_mom_True_init_zero - Fold 1: MSE = 0.0896, R2 = 0.8763\n",
      "Run Polynomial_lr_0.01_mini_mom_True_init_zero - Fold 2: MSE = 0.0945, R2 = 0.8685\n",
      "Run Polynomial_lr_0.01_mini_mom_True_init_zero - Fold 3: MSE = 0.0924, R2 = 0.8705\n",
      "Run Polynomial_lr_0.01_mini_mom_True_init_zero - Fold 4: MSE = 0.0855, R2 = 0.8707\n",
      "Run Polynomial_lr_0.01_mini_mom_True_init_zero - Average CV MSE: 0.0938, Average CV R2: 0.8661\n",
      "Completed run: Polynomial_lr_0.01_mini_mom_True_init_zero => CV R2: 0.8661\n",
      "🏃 View run Polynomial_lr_0.01_mini_mom_True_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/a6a8026c96e1401fad096b5d796279c3\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Polynomial_lr_0.01_mini_mom_True_init_xavier - Fold 0: MSE = 0.0908, R2 = 0.8685\n",
      "Run Polynomial_lr_0.01_mini_mom_True_init_xavier - Fold 1: MSE = 0.0883, R2 = 0.8780\n",
      "Run Polynomial_lr_0.01_mini_mom_True_init_xavier - Fold 2: MSE = 0.0919, R2 = 0.8720\n",
      "Run Polynomial_lr_0.01_mini_mom_True_init_xavier - Fold 3: MSE = 0.1422, R2 = 0.8007\n",
      "Run Polynomial_lr_0.01_mini_mom_True_init_xavier - Fold 4: MSE = 0.1705, R2 = 0.7420\n",
      "Run Polynomial_lr_0.01_mini_mom_True_init_xavier - Average CV MSE: 0.1168, Average CV R2: 0.8322\n",
      "Completed run: Polynomial_lr_0.01_mini_mom_True_init_xavier => CV R2: 0.8322\n",
      "🏃 View run Polynomial_lr_0.01_mini_mom_True_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/44af6fc9b01340a7aef130095d45da46\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Polynomial_lr_0.01_mini_mom_False_init_zero - Fold 0: MSE = 0.0908, R2 = 0.8686\n",
      "Run Polynomial_lr_0.01_mini_mom_False_init_zero - Fold 1: MSE = 0.0885, R2 = 0.8778\n",
      "Run Polynomial_lr_0.01_mini_mom_False_init_zero - Fold 2: MSE = 0.0887, R2 = 0.8765\n",
      "Run Polynomial_lr_0.01_mini_mom_False_init_zero - Fold 3: MSE = 0.0837, R2 = 0.8827\n",
      "Run Polynomial_lr_0.01_mini_mom_False_init_zero - Fold 4: MSE = 0.0812, R2 = 0.8772\n",
      "Run Polynomial_lr_0.01_mini_mom_False_init_zero - Average CV MSE: 0.0866, Average CV R2: 0.8765\n",
      "Completed run: Polynomial_lr_0.01_mini_mom_False_init_zero => CV R2: 0.8765\n",
      "🏃 View run Polynomial_lr_0.01_mini_mom_False_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/74f43e4c15d9413db3969482ef1a1b67\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Polynomial_lr_0.01_mini_mom_False_init_xavier - Fold 0: MSE = 0.0916, R2 = 0.8673\n",
      "Run Polynomial_lr_0.01_mini_mom_False_init_xavier - Fold 1: MSE = 0.0896, R2 = 0.8763\n",
      "Run Polynomial_lr_0.01_mini_mom_False_init_xavier - Fold 2: MSE = 0.0892, R2 = 0.8758\n",
      "Run Polynomial_lr_0.01_mini_mom_False_init_xavier - Fold 3: MSE = 0.0844, R2 = 0.8817\n",
      "Run Polynomial_lr_0.01_mini_mom_False_init_xavier - Fold 4: MSE = 0.0807, R2 = 0.8778\n",
      "Run Polynomial_lr_0.01_mini_mom_False_init_xavier - Average CV MSE: 0.0871, Average CV R2: 0.8758\n",
      "Completed run: Polynomial_lr_0.01_mini_mom_False_init_xavier => CV R2: 0.8758\n",
      "🏃 View run Polynomial_lr_0.01_mini_mom_False_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/aabd5ed35f4e468e8ce3dadc1f3f8c38\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Polynomial_lr_0.01_batch_mom_True_init_zero - Fold 0: MSE = 0.7069, R2 = -0.0239\n",
      "Run Polynomial_lr_0.01_batch_mom_True_init_zero - Fold 1: MSE = 0.5672, R2 = 0.2166\n",
      "Run Polynomial_lr_0.01_batch_mom_True_init_zero - Fold 2: MSE = 0.5415, R2 = 0.2463\n",
      "Run Polynomial_lr_0.01_batch_mom_True_init_zero - Fold 3: MSE = 0.6401, R2 = 0.1028\n",
      "Run Polynomial_lr_0.01_batch_mom_True_init_zero - Fold 4: MSE = 0.6372, R2 = 0.0357\n",
      "Run Polynomial_lr_0.01_batch_mom_True_init_zero - Average CV MSE: 0.6186, Average CV R2: 0.1155\n",
      "Completed run: Polynomial_lr_0.01_batch_mom_True_init_zero => CV R2: 0.1155\n",
      "🏃 View run Polynomial_lr_0.01_batch_mom_True_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/91f53c12721947faac5b7f3bfaaeae0e\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Polynomial_lr_0.01_batch_mom_True_init_xavier - Fold 0: MSE = 0.6771, R2 = 0.0193\n",
      "Run Polynomial_lr_0.01_batch_mom_True_init_xavier - Fold 1: MSE = 0.5469, R2 = 0.2446\n",
      "Run Polynomial_lr_0.01_batch_mom_True_init_xavier - Fold 2: MSE = 0.5355, R2 = 0.2546\n",
      "Run Polynomial_lr_0.01_batch_mom_True_init_xavier - Fold 3: MSE = 0.6365, R2 = 0.1079\n",
      "Run Polynomial_lr_0.01_batch_mom_True_init_xavier - Fold 4: MSE = 0.6034, R2 = 0.0869\n",
      "Run Polynomial_lr_0.01_batch_mom_True_init_xavier - Average CV MSE: 0.5999, Average CV R2: 0.1427\n",
      "Completed run: Polynomial_lr_0.01_batch_mom_True_init_xavier => CV R2: 0.1427\n",
      "🏃 View run Polynomial_lr_0.01_batch_mom_True_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/bdf2370a665c45ea93457e512e293f69\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Polynomial_lr_0.01_batch_mom_False_init_zero - Fold 0: MSE = 22.8433, R2 = -32.0843\n",
      "Run Polynomial_lr_0.01_batch_mom_False_init_zero - Fold 1: MSE = 20.2427, R2 = -26.9594\n",
      "Run Polynomial_lr_0.01_batch_mom_False_init_zero - Fold 2: MSE = 20.7311, R2 = -27.8573\n",
      "Run Polynomial_lr_0.01_batch_mom_False_init_zero - Fold 3: MSE = 21.9016, R2 = -29.6962\n",
      "Run Polynomial_lr_0.01_batch_mom_False_init_zero - Fold 4: MSE = 22.1397, R2 = -32.5039\n",
      "Run Polynomial_lr_0.01_batch_mom_False_init_zero - Average CV MSE: 21.5717, Average CV R2: -29.8202\n",
      "Completed run: Polynomial_lr_0.01_batch_mom_False_init_zero => CV R2: -29.8202\n",
      "🏃 View run Polynomial_lr_0.01_batch_mom_False_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/1c64084069004e20a6b7eb98c7269b3f\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Polynomial_lr_0.01_batch_mom_False_init_xavier - Fold 0: MSE = 22.9661, R2 = -32.2621\n",
      "Run Polynomial_lr_0.01_batch_mom_False_init_xavier - Fold 1: MSE = 20.1594, R2 = -26.8443\n",
      "Run Polynomial_lr_0.01_batch_mom_False_init_xavier - Fold 2: MSE = 20.1403, R2 = -27.0349\n",
      "Run Polynomial_lr_0.01_batch_mom_False_init_xavier - Fold 3: MSE = 22.3685, R2 = -30.3506\n",
      "Run Polynomial_lr_0.01_batch_mom_False_init_xavier - Fold 4: MSE = 21.9773, R2 = -32.2581\n",
      "Run Polynomial_lr_0.01_batch_mom_False_init_xavier - Average CV MSE: 21.5223, Average CV R2: -29.7500\n",
      "Completed run: Polynomial_lr_0.01_batch_mom_False_init_xavier => CV R2: -29.7500\n",
      "🏃 View run Polynomial_lr_0.01_batch_mom_False_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/9faa2d933f584373a5d7414adf19553e\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Polynomial_lr_0.001_sto_mom_True_init_zero - Fold 0: MSE = inf, R2 = -inf\n",
      "Run Polynomial_lr_0.001_sto_mom_True_init_zero - Fold 1: MSE = inf, R2 = -inf\n",
      "Run Polynomial_lr_0.001_sto_mom_True_init_zero - Fold 2: MSE = inf, R2 = -inf\n",
      "Run Polynomial_lr_0.001_sto_mom_True_init_zero - Fold 3: MSE = inf, R2 = -inf\n",
      "Run Polynomial_lr_0.001_sto_mom_True_init_zero - Fold 4: MSE = inf, R2 = -inf\n",
      "Run Polynomial_lr_0.001_sto_mom_True_init_zero - Average CV MSE: inf, Average CV R2: -inf\n",
      "Completed run: Polynomial_lr_0.001_sto_mom_True_init_zero => CV R2: -inf\n",
      "🏃 View run Polynomial_lr_0.001_sto_mom_True_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/712b3700a0854ab8a7e9dfbecadcdea2\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Polynomial_lr_0.001_sto_mom_True_init_xavier - Fold 0: MSE = inf, R2 = -inf\n",
      "Run Polynomial_lr_0.001_sto_mom_True_init_xavier - Fold 1: MSE = inf, R2 = -inf\n",
      "Run Polynomial_lr_0.001_sto_mom_True_init_xavier - Fold 2: MSE = inf, R2 = -inf\n",
      "Run Polynomial_lr_0.001_sto_mom_True_init_xavier - Fold 3: MSE = inf, R2 = -inf\n",
      "Run Polynomial_lr_0.001_sto_mom_True_init_xavier - Fold 4: MSE = 1636657366720175081696538179199253544285456866340195457391243180488085785544505081573342379469603024027553269123555295081515746852575671692748896699860235558935971465235083190213506821157151344462559296187754508253789920756297234986437445242334066780718800975558249387205273968432050601984.0000, R2 = -2476740724447112193177494756179315827977382875333922355177545940640230420800385784719642275659361997585319236991043719620098384523467778182133375202605698621209498085274896668534408891093030736142751634874698825459241967471945797744901915342162521008480392634573794704546990791804787359744.0000\n",
      "Run Polynomial_lr_0.001_sto_mom_True_init_xavier - Average CV MSE: inf, Average CV R2: -inf\n",
      "Completed run: Polynomial_lr_0.001_sto_mom_True_init_xavier => CV R2: -inf\n",
      "🏃 View run Polynomial_lr_0.001_sto_mom_True_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/163b7a02abd54e1fbfb263b4be9af7b8\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Polynomial_lr_0.001_sto_mom_False_init_zero - Fold 0: MSE = 0.0892, R2 = 0.8708\n",
      "Run Polynomial_lr_0.001_sto_mom_False_init_zero - Fold 1: MSE = 0.0898, R2 = 0.8759\n",
      "Run Polynomial_lr_0.001_sto_mom_False_init_zero - Fold 2: MSE = 0.0895, R2 = 0.8754\n",
      "Run Polynomial_lr_0.001_sto_mom_False_init_zero - Fold 3: MSE = 0.0849, R2 = 0.8810\n",
      "Run Polynomial_lr_0.001_sto_mom_False_init_zero - Fold 4: MSE = 0.0803, R2 = 0.8785\n",
      "Run Polynomial_lr_0.001_sto_mom_False_init_zero - Average CV MSE: 0.0867, Average CV R2: 0.8763\n",
      "Completed run: Polynomial_lr_0.001_sto_mom_False_init_zero => CV R2: 0.8763\n",
      "🏃 View run Polynomial_lr_0.001_sto_mom_False_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/0a2ff0d602f64575bcee1d7789bbfc4e\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Polynomial_lr_0.001_sto_mom_False_init_xavier - Fold 0: MSE = 0.0940, R2 = 0.8638\n",
      "Run Polynomial_lr_0.001_sto_mom_False_init_xavier - Fold 1: MSE = 0.0906, R2 = 0.8749\n",
      "Run Polynomial_lr_0.001_sto_mom_False_init_xavier - Fold 2: MSE = 0.0892, R2 = 0.8759\n",
      "Run Polynomial_lr_0.001_sto_mom_False_init_xavier - Fold 3: MSE = 0.0867, R2 = 0.8785\n",
      "Run Polynomial_lr_0.001_sto_mom_False_init_xavier - Fold 4: MSE = 0.0845, R2 = 0.8721\n",
      "Run Polynomial_lr_0.001_sto_mom_False_init_xavier - Average CV MSE: 0.0890, Average CV R2: 0.8730\n",
      "Completed run: Polynomial_lr_0.001_sto_mom_False_init_xavier => CV R2: 0.8730\n",
      "🏃 View run Polynomial_lr_0.001_sto_mom_False_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/2b97af99a23d42abbfce8fd86e7e818c\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Polynomial_lr_0.001_mini_mom_True_init_zero - Fold 0: MSE = 0.0933, R2 = 0.8649\n",
      "Run Polynomial_lr_0.001_mini_mom_True_init_zero - Fold 1: MSE = 0.0931, R2 = 0.8714\n",
      "Run Polynomial_lr_0.001_mini_mom_True_init_zero - Fold 2: MSE = 0.0888, R2 = 0.8764\n",
      "Run Polynomial_lr_0.001_mini_mom_True_init_zero - Fold 3: MSE = 0.0828, R2 = 0.8839\n",
      "Run Polynomial_lr_0.001_mini_mom_True_init_zero - Fold 4: MSE = 0.0803, R2 = 0.8785\n",
      "Run Polynomial_lr_0.001_mini_mom_True_init_zero - Average CV MSE: 0.0877, Average CV R2: 0.8750\n",
      "Completed run: Polynomial_lr_0.001_mini_mom_True_init_zero => CV R2: 0.8750\n",
      "🏃 View run Polynomial_lr_0.001_mini_mom_True_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/4b1058d755a64148ac98088f0cfd7a58\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Polynomial_lr_0.001_mini_mom_True_init_xavier - Fold 0: MSE = 0.0904, R2 = 0.8691\n",
      "Run Polynomial_lr_0.001_mini_mom_True_init_xavier - Fold 1: MSE = 0.0890, R2 = 0.8771\n",
      "Run Polynomial_lr_0.001_mini_mom_True_init_xavier - Fold 2: MSE = 0.0907, R2 = 0.8737\n",
      "Run Polynomial_lr_0.001_mini_mom_True_init_xavier - Fold 3: MSE = 0.0831, R2 = 0.8835\n",
      "Run Polynomial_lr_0.001_mini_mom_True_init_xavier - Fold 4: MSE = 0.0804, R2 = 0.8783\n",
      "Run Polynomial_lr_0.001_mini_mom_True_init_xavier - Average CV MSE: 0.0867, Average CV R2: 0.8763\n",
      "Completed run: Polynomial_lr_0.001_mini_mom_True_init_xavier => CV R2: 0.8763\n",
      "🏃 View run Polynomial_lr_0.001_mini_mom_True_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/754a83ee2aed4668bbec4002ba36377e\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Polynomial_lr_0.001_mini_mom_False_init_zero - Fold 0: MSE = 0.5137, R2 = 0.2560\n",
      "Run Polynomial_lr_0.001_mini_mom_False_init_zero - Fold 1: MSE = 0.3813, R2 = 0.4733\n",
      "Run Polynomial_lr_0.001_mini_mom_False_init_zero - Fold 2: MSE = 0.3316, R2 = 0.5384\n",
      "Run Polynomial_lr_0.001_mini_mom_False_init_zero - Fold 3: MSE = 0.4391, R2 = 0.3846\n",
      "Run Polynomial_lr_0.001_mini_mom_False_init_zero - Fold 4: MSE = 0.3977, R2 = 0.3982\n",
      "Run Polynomial_lr_0.001_mini_mom_False_init_zero - Average CV MSE: 0.4127, Average CV R2: 0.4101\n",
      "Completed run: Polynomial_lr_0.001_mini_mom_False_init_zero => CV R2: 0.4101\n",
      "🏃 View run Polynomial_lr_0.001_mini_mom_False_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/6923ac7c7e4242fb91bbfa570a8a1f93\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Polynomial_lr_0.001_mini_mom_False_init_xavier - Fold 0: MSE = 0.4930, R2 = 0.2860\n",
      "Run Polynomial_lr_0.001_mini_mom_False_init_xavier - Fold 1: MSE = 0.3922, R2 = 0.4584\n",
      "Run Polynomial_lr_0.001_mini_mom_False_init_xavier - Fold 2: MSE = 0.3157, R2 = 0.5605\n",
      "Run Polynomial_lr_0.001_mini_mom_False_init_xavier - Fold 3: MSE = 0.4419, R2 = 0.3807\n",
      "Run Polynomial_lr_0.001_mini_mom_False_init_xavier - Fold 4: MSE = 0.3935, R2 = 0.4045\n",
      "Run Polynomial_lr_0.001_mini_mom_False_init_xavier - Average CV MSE: 0.4073, Average CV R2: 0.4180\n",
      "Completed run: Polynomial_lr_0.001_mini_mom_False_init_xavier => CV R2: 0.4180\n",
      "🏃 View run Polynomial_lr_0.001_mini_mom_False_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/10116ef9106c467385d466bf9d2595c5\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Polynomial_lr_0.001_batch_mom_True_init_zero - Fold 0: MSE = 26.2869, R2 = -37.0717\n",
      "Run Polynomial_lr_0.001_batch_mom_True_init_zero - Fold 1: MSE = 22.5665, R2 = -30.1690\n",
      "Run Polynomial_lr_0.001_batch_mom_True_init_zero - Fold 2: MSE = 23.0938, R2 = -31.1462\n",
      "Run Polynomial_lr_0.001_batch_mom_True_init_zero - Fold 3: MSE = 24.2580, R2 = -32.9989\n",
      "Run Polynomial_lr_0.001_batch_mom_True_init_zero - Fold 4: MSE = 23.8008, R2 = -35.0176\n",
      "Run Polynomial_lr_0.001_batch_mom_True_init_zero - Average CV MSE: 24.0012, Average CV R2: -33.2807\n",
      "Completed run: Polynomial_lr_0.001_batch_mom_True_init_zero => CV R2: -33.2807\n",
      "🏃 View run Polynomial_lr_0.001_batch_mom_True_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/5a52cdf952f149168c135a2ca51e8def\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Polynomial_lr_0.001_batch_mom_True_init_xavier - Fold 0: MSE = 26.5969, R2 = -37.5206\n",
      "Run Polynomial_lr_0.001_batch_mom_True_init_xavier - Fold 1: MSE = 23.4255, R2 = -31.3556\n",
      "Run Polynomial_lr_0.001_batch_mom_True_init_xavier - Fold 2: MSE = 22.7628, R2 = -30.6854\n",
      "Run Polynomial_lr_0.001_batch_mom_True_init_xavier - Fold 3: MSE = 24.9236, R2 = -33.9317\n",
      "Run Polynomial_lr_0.001_batch_mom_True_init_xavier - Fold 4: MSE = 24.1569, R2 = -35.5565\n",
      "Run Polynomial_lr_0.001_batch_mom_True_init_xavier - Average CV MSE: 24.3731, Average CV R2: -33.8100\n",
      "Completed run: Polynomial_lr_0.001_batch_mom_True_init_xavier => CV R2: -33.8100\n",
      "🏃 View run Polynomial_lr_0.001_batch_mom_True_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/8b64314883e64005a2c822d04ec6ad88\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Polynomial_lr_0.001_batch_mom_False_init_zero - Fold 0: MSE = 91.3713, R2 = -131.3343\n",
      "Run Polynomial_lr_0.001_batch_mom_False_init_zero - Fold 1: MSE = 91.9468, R2 = -125.9977\n",
      "Run Polynomial_lr_0.001_batch_mom_False_init_zero - Fold 2: MSE = 92.6729, R2 = -127.9993\n",
      "Run Polynomial_lr_0.001_batch_mom_False_init_zero - Fold 3: MSE = 92.7968, R2 = -129.0597\n",
      "Run Polynomial_lr_0.001_batch_mom_False_init_zero - Fold 4: MSE = 93.9004, R2 = -141.0987\n",
      "Run Polynomial_lr_0.001_batch_mom_False_init_zero - Average CV MSE: 92.5376, Average CV R2: -131.0979\n",
      "Completed run: Polynomial_lr_0.001_batch_mom_False_init_zero => CV R2: -131.0979\n",
      "🏃 View run Polynomial_lr_0.001_batch_mom_False_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/d784494bdc46478bba4322eb55dd5ebe\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Polynomial_lr_0.001_batch_mom_False_init_xavier - Fold 0: MSE = 96.8126, R2 = -139.2150\n",
      "Run Polynomial_lr_0.001_batch_mom_False_init_xavier - Fold 1: MSE = 90.2341, R2 = -123.6322\n",
      "Run Polynomial_lr_0.001_batch_mom_False_init_xavier - Fold 2: MSE = 88.2367, R2 = -121.8243\n",
      "Run Polynomial_lr_0.001_batch_mom_False_init_xavier - Fold 3: MSE = 90.9704, R2 = -126.4999\n",
      "Run Polynomial_lr_0.001_batch_mom_False_init_xavier - Fold 4: MSE = 96.4204, R2 = -144.9123\n",
      "Run Polynomial_lr_0.001_batch_mom_False_init_xavier - Average CV MSE: 92.5349, Average CV R2: -131.2167\n",
      "Completed run: Polynomial_lr_0.001_batch_mom_False_init_xavier => CV R2: -131.2167\n",
      "🏃 View run Polynomial_lr_0.001_batch_mom_False_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/ec80c210cf7548c6ba1f63cc6809f8d7\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Polynomial_lr_0.0001_sto_mom_True_init_zero - Fold 0: MSE = 0.0897, R2 = 0.8700\n",
      "Run Polynomial_lr_0.0001_sto_mom_True_init_zero - Fold 1: MSE = 0.0877, R2 = 0.8789\n",
      "Run Polynomial_lr_0.0001_sto_mom_True_init_zero - Fold 2: MSE = 0.1206, R2 = 0.8321\n",
      "Run Polynomial_lr_0.0001_sto_mom_True_init_zero - Fold 3: MSE = 0.0857, R2 = 0.8798\n",
      "Run Polynomial_lr_0.0001_sto_mom_True_init_zero - Fold 4: MSE = 0.0823, R2 = 0.8754\n",
      "Run Polynomial_lr_0.0001_sto_mom_True_init_zero - Average CV MSE: 0.0932, Average CV R2: 0.8673\n",
      "Completed run: Polynomial_lr_0.0001_sto_mom_True_init_zero => CV R2: 0.8673\n",
      "🏃 View run Polynomial_lr_0.0001_sto_mom_True_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/e7928a7ff3ce41e484427f2be4f0f347\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Polynomial_lr_0.0001_sto_mom_True_init_xavier - Fold 0: MSE = 0.0919, R2 = 0.8669\n",
      "Run Polynomial_lr_0.0001_sto_mom_True_init_xavier - Fold 1: MSE = 0.0891, R2 = 0.8769\n",
      "Run Polynomial_lr_0.0001_sto_mom_True_init_xavier - Fold 2: MSE = 0.0953, R2 = 0.8674\n",
      "Run Polynomial_lr_0.0001_sto_mom_True_init_xavier - Fold 3: MSE = 0.0833, R2 = 0.8832\n",
      "Run Polynomial_lr_0.0001_sto_mom_True_init_xavier - Fold 4: MSE = 0.0812, R2 = 0.8771\n",
      "Run Polynomial_lr_0.0001_sto_mom_True_init_xavier - Average CV MSE: 0.0882, Average CV R2: 0.8743\n",
      "Completed run: Polynomial_lr_0.0001_sto_mom_True_init_xavier => CV R2: 0.8743\n",
      "🏃 View run Polynomial_lr_0.0001_sto_mom_True_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/9289e4643d724446a0c3753a24b07934\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Polynomial_lr_0.0001_sto_mom_False_init_zero - Fold 0: MSE = 0.0943, R2 = 0.8634\n",
      "Run Polynomial_lr_0.0001_sto_mom_False_init_zero - Fold 1: MSE = 0.0917, R2 = 0.8733\n",
      "Run Polynomial_lr_0.0001_sto_mom_False_init_zero - Fold 2: MSE = 0.0933, R2 = 0.8701\n",
      "Run Polynomial_lr_0.0001_sto_mom_False_init_zero - Fold 3: MSE = 0.0858, R2 = 0.8798\n",
      "Run Polynomial_lr_0.0001_sto_mom_False_init_zero - Fold 4: MSE = 0.0819, R2 = 0.8760\n",
      "Run Polynomial_lr_0.0001_sto_mom_False_init_zero - Average CV MSE: 0.0894, Average CV R2: 0.8725\n",
      "Completed run: Polynomial_lr_0.0001_sto_mom_False_init_zero => CV R2: 0.8725\n",
      "🏃 View run Polynomial_lr_0.0001_sto_mom_False_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/d7abdbbeba2e45f292487969cda5302b\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Polynomial_lr_0.0001_sto_mom_False_init_xavier - Fold 0: MSE = 0.0954, R2 = 0.8618\n",
      "Run Polynomial_lr_0.0001_sto_mom_False_init_xavier - Fold 1: MSE = 0.0960, R2 = 0.8673\n",
      "Run Polynomial_lr_0.0001_sto_mom_False_init_xavier - Fold 2: MSE = 0.0916, R2 = 0.8724\n",
      "Run Polynomial_lr_0.0001_sto_mom_False_init_xavier - Fold 3: MSE = 0.0852, R2 = 0.8805\n",
      "Run Polynomial_lr_0.0001_sto_mom_False_init_xavier - Fold 4: MSE = 0.0832, R2 = 0.8741\n",
      "Run Polynomial_lr_0.0001_sto_mom_False_init_xavier - Average CV MSE: 0.0903, Average CV R2: 0.8712\n",
      "Completed run: Polynomial_lr_0.0001_sto_mom_False_init_xavier => CV R2: 0.8712\n",
      "🏃 View run Polynomial_lr_0.0001_sto_mom_False_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/255cf03a970d4826b8de0a3542cd048d\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Polynomial_lr_0.0001_mini_mom_True_init_zero - Fold 0: MSE = 0.5116, R2 = 0.2591\n",
      "Run Polynomial_lr_0.0001_mini_mom_True_init_zero - Fold 1: MSE = 0.3805, R2 = 0.4744\n",
      "Run Polynomial_lr_0.0001_mini_mom_True_init_zero - Fold 2: MSE = 0.3306, R2 = 0.5398\n",
      "Run Polynomial_lr_0.0001_mini_mom_True_init_zero - Fold 3: MSE = 0.4363, R2 = 0.3885\n",
      "Run Polynomial_lr_0.0001_mini_mom_True_init_zero - Fold 4: MSE = 0.3953, R2 = 0.4017\n",
      "Run Polynomial_lr_0.0001_mini_mom_True_init_zero - Average CV MSE: 0.4109, Average CV R2: 0.4127\n",
      "Completed run: Polynomial_lr_0.0001_mini_mom_True_init_zero => CV R2: 0.4127\n",
      "🏃 View run Polynomial_lr_0.0001_mini_mom_True_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/5f06cf7ca9f745df9cb754b3d84463a4\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Polynomial_lr_0.0001_mini_mom_True_init_xavier - Fold 0: MSE = 0.5562, R2 = 0.1944\n",
      "Run Polynomial_lr_0.0001_mini_mom_True_init_xavier - Fold 1: MSE = 0.3803, R2 = 0.4747\n",
      "Run Polynomial_lr_0.0001_mini_mom_True_init_xavier - Fold 2: MSE = 0.3373, R2 = 0.5305\n",
      "Run Polynomial_lr_0.0001_mini_mom_True_init_xavier - Fold 3: MSE = 0.4042, R2 = 0.4335\n",
      "Run Polynomial_lr_0.0001_mini_mom_True_init_xavier - Fold 4: MSE = 0.3894, R2 = 0.4108\n",
      "Run Polynomial_lr_0.0001_mini_mom_True_init_xavier - Average CV MSE: 0.4135, Average CV R2: 0.4088\n",
      "Completed run: Polynomial_lr_0.0001_mini_mom_True_init_xavier => CV R2: 0.4088\n",
      "🏃 View run Polynomial_lr_0.0001_mini_mom_True_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/d2e8af874e594a1995509aa40e356f90\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Polynomial_lr_0.0001_mini_mom_False_init_zero - Fold 0: MSE = 25.5774, R2 = -36.0440\n",
      "Run Polynomial_lr_0.0001_mini_mom_False_init_zero - Fold 1: MSE = 22.9024, R2 = -30.6330\n",
      "Run Polynomial_lr_0.0001_mini_mom_False_init_zero - Fold 2: MSE = 23.5271, R2 = -31.7493\n",
      "Run Polynomial_lr_0.0001_mini_mom_False_init_zero - Fold 3: MSE = 24.6732, R2 = -33.5808\n",
      "Run Polynomial_lr_0.0001_mini_mom_False_init_zero - Fold 4: MSE = 25.0161, R2 = -36.8567\n",
      "Run Polynomial_lr_0.0001_mini_mom_False_init_zero - Average CV MSE: 24.3392, Average CV R2: -33.7728\n",
      "Completed run: Polynomial_lr_0.0001_mini_mom_False_init_zero => CV R2: -33.7728\n",
      "🏃 View run Polynomial_lr_0.0001_mini_mom_False_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/03933843a6094656b98adba4cf24b1e9\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Polynomial_lr_0.0001_mini_mom_False_init_xavier - Fold 0: MSE = 26.0799, R2 = -36.7719\n",
      "Run Polynomial_lr_0.0001_mini_mom_False_init_xavier - Fold 1: MSE = 22.4794, R2 = -30.0488\n",
      "Run Polynomial_lr_0.0001_mini_mom_False_init_xavier - Fold 2: MSE = 25.6041, R2 = -34.6405\n",
      "Run Polynomial_lr_0.0001_mini_mom_False_init_xavier - Fold 3: MSE = 24.4682, R2 = -33.2935\n",
      "Run Polynomial_lr_0.0001_mini_mom_False_init_xavier - Fold 4: MSE = 24.9276, R2 = -36.7227\n",
      "Run Polynomial_lr_0.0001_mini_mom_False_init_xavier - Average CV MSE: 24.7119, Average CV R2: -34.2955\n",
      "Completed run: Polynomial_lr_0.0001_mini_mom_False_init_xavier => CV R2: -34.2955\n",
      "🏃 View run Polynomial_lr_0.0001_mini_mom_False_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/334f525d0e7e4ef0a4be1b3ded737951\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Polynomial_lr_0.0001_batch_mom_True_init_zero - Fold 0: MSE = 95.4998, R2 = -137.3137\n",
      "Run Polynomial_lr_0.0001_batch_mom_True_init_zero - Fold 1: MSE = 96.0544, R2 = -131.6712\n",
      "Run Polynomial_lr_0.0001_batch_mom_True_init_zero - Fold 2: MSE = 96.7904, R2 = -133.7308\n",
      "Run Polynomial_lr_0.0001_batch_mom_True_init_zero - Fold 3: MSE = 96.9458, R2 = -134.8748\n",
      "Run Polynomial_lr_0.0001_batch_mom_True_init_zero - Fold 4: MSE = 98.0729, R2 = -147.4129\n",
      "Run Polynomial_lr_0.0001_batch_mom_True_init_zero - Average CV MSE: 96.6727, Average CV R2: -137.0007\n",
      "Completed run: Polynomial_lr_0.0001_batch_mom_True_init_zero => CV R2: -137.0007\n",
      "🏃 View run Polynomial_lr_0.0001_batch_mom_True_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/e99fccbaf4ce4fe2bd0eb543244b0da9\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Polynomial_lr_0.0001_batch_mom_True_init_xavier - Fold 0: MSE = 91.6478, R2 = -131.7347\n",
      "Run Polynomial_lr_0.0001_batch_mom_True_init_xavier - Fold 1: MSE = 94.0152, R2 = -128.8547\n",
      "Run Polynomial_lr_0.0001_batch_mom_True_init_xavier - Fold 2: MSE = 98.1284, R2 = -135.5932\n",
      "Run Polynomial_lr_0.0001_batch_mom_True_init_xavier - Fold 3: MSE = 100.9312, R2 = -140.4605\n",
      "Run Polynomial_lr_0.0001_batch_mom_True_init_xavier - Fold 4: MSE = 101.6277, R2 = -152.7924\n",
      "Run Polynomial_lr_0.0001_batch_mom_True_init_xavier - Average CV MSE: 97.2701, Average CV R2: -137.8871\n",
      "Completed run: Polynomial_lr_0.0001_batch_mom_True_init_xavier => CV R2: -137.8871\n",
      "🏃 View run Polynomial_lr_0.0001_batch_mom_True_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/efe9113db67245e39701a676806ea1ad\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Polynomial_lr_0.0001_batch_mom_False_init_zero - Fold 0: MSE = 154.9751, R2 = -223.4526\n",
      "Run Polynomial_lr_0.0001_batch_mom_False_init_zero - Fold 1: MSE = 155.6230, R2 = -213.9480\n",
      "Run Polynomial_lr_0.0001_batch_mom_False_init_zero - Fold 2: MSE = 155.5959, R2 = -215.5873\n",
      "Run Polynomial_lr_0.0001_batch_mom_False_init_zero - Fold 3: MSE = 155.4312, R2 = -216.8451\n",
      "Run Polynomial_lr_0.0001_batch_mom_False_init_zero - Fold 4: MSE = 155.8460, R2 = -234.8405\n",
      "Run Polynomial_lr_0.0001_batch_mom_False_init_zero - Average CV MSE: 155.4942, Average CV R2: -220.9347\n",
      "Completed run: Polynomial_lr_0.0001_batch_mom_False_init_zero => CV R2: -220.9347\n",
      "🏃 View run Polynomial_lr_0.0001_batch_mom_False_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/5eb0e0db149d4bf1a296f1d0581b3108\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Polynomial_lr_0.0001_batch_mom_False_init_xavier - Fold 0: MSE = 150.4967, R2 = -216.9664\n",
      "Run Polynomial_lr_0.0001_batch_mom_False_init_xavier - Fold 1: MSE = 161.3653, R2 = -221.8792\n",
      "Run Polynomial_lr_0.0001_batch_mom_False_init_xavier - Fold 2: MSE = 154.8771, R2 = -214.5867\n",
      "Run Polynomial_lr_0.0001_batch_mom_False_init_xavier - Fold 3: MSE = 162.2733, R2 = -226.4347\n",
      "Run Polynomial_lr_0.0001_batch_mom_False_init_xavier - Fold 4: MSE = 162.4177, R2 = -244.7854\n",
      "Run Polynomial_lr_0.0001_batch_mom_False_init_xavier - Average CV MSE: 158.2860, Average CV R2: -224.9305\n",
      "Completed run: Polynomial_lr_0.0001_batch_mom_False_init_xavier => CV R2: -224.9305\n",
      "🏃 View run Polynomial_lr_0.0001_batch_mom_False_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/ad65025ee3924d8485412962078e8497\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Lasso_lr_0.01_sto_mom_True_init_zero - Fold 0: MSE = 283.0778, R2 = -408.9855\n",
      "Run Lasso_lr_0.01_sto_mom_True_init_zero - Fold 1: MSE = 276.4887, R2 = -380.8888\n",
      "Run Lasso_lr_0.01_sto_mom_True_init_zero - Fold 2: MSE = 199.6388, R2 = -276.8943\n",
      "Run Lasso_lr_0.01_sto_mom_True_init_zero - Fold 3: MSE = 236.9170, R2 = -331.0518\n",
      "Run Lasso_lr_0.01_sto_mom_True_init_zero - Fold 4: MSE = 315.4368, R2 = -476.3480\n",
      "Run Lasso_lr_0.01_sto_mom_True_init_zero - Average CV MSE: 262.3118, Average CV R2: -374.8337\n",
      "Completed run: Lasso_lr_0.01_sto_mom_True_init_zero => CV R2: -374.8337\n",
      "🏃 View run Lasso_lr_0.01_sto_mom_True_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/a23144ea8d08475a804afdeb27bed397\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Lasso_lr_0.01_sto_mom_True_init_xavier - Fold 0: MSE = 221.9442, R2 = -320.4449\n",
      "Run Lasso_lr_0.01_sto_mom_True_init_xavier - Fold 1: MSE = 250.7905, R2 = -345.3942\n",
      "Run Lasso_lr_0.01_sto_mom_True_init_xavier - Fold 2: MSE = 227.2981, R2 = -315.3956\n",
      "Run Lasso_lr_0.01_sto_mom_True_init_xavier - Fold 3: MSE = 198.3426, R2 = -276.9878\n",
      "Run Lasso_lr_0.01_sto_mom_True_init_xavier - Fold 4: MSE = 232.4233, R2 = -350.7244\n",
      "Run Lasso_lr_0.01_sto_mom_True_init_xavier - Average CV MSE: 226.1597, Average CV R2: -321.7894\n",
      "Completed run: Lasso_lr_0.01_sto_mom_True_init_xavier => CV R2: -321.7894\n",
      "🏃 View run Lasso_lr_0.01_sto_mom_True_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/c815407074464f699054779e33c7865a\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Lasso_lr_0.01_sto_mom_False_init_zero - Fold 0: MSE = 175.4512, R2 = -253.1083\n",
      "Run Lasso_lr_0.01_sto_mom_False_init_zero - Fold 1: MSE = 170.8672, R2 = -235.0034\n",
      "Run Lasso_lr_0.01_sto_mom_False_init_zero - Fold 2: MSE = 172.0495, R2 = -238.4903\n",
      "Run Lasso_lr_0.01_sto_mom_False_init_zero - Fold 3: MSE = 184.3796, R2 = -257.4179\n",
      "Run Lasso_lr_0.01_sto_mom_False_init_zero - Fold 4: MSE = 170.2096, R2 = -256.5769\n",
      "Run Lasso_lr_0.01_sto_mom_False_init_zero - Average CV MSE: 174.5914, Average CV R2: -248.1194\n",
      "Completed run: Lasso_lr_0.01_sto_mom_False_init_zero => CV R2: -248.1194\n",
      "🏃 View run Lasso_lr_0.01_sto_mom_False_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/4b3d92ac49984682a5d87619e8935e93\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Lasso_lr_0.01_sto_mom_False_init_xavier - Fold 0: MSE = 178.2440, R2 = -257.1532\n",
      "Run Lasso_lr_0.01_sto_mom_False_init_xavier - Fold 1: MSE = 172.8327, R2 = -237.7181\n",
      "Run Lasso_lr_0.01_sto_mom_False_init_xavier - Fold 2: MSE = 170.7486, R2 = -236.6795\n",
      "Run Lasso_lr_0.01_sto_mom_False_init_xavier - Fold 3: MSE = 173.3555, R2 = -241.9671\n",
      "Run Lasso_lr_0.01_sto_mom_False_init_xavier - Fold 4: MSE = 169.0175, R2 = -254.7728\n",
      "Run Lasso_lr_0.01_sto_mom_False_init_xavier - Average CV MSE: 172.8396, Average CV R2: -245.6581\n",
      "Completed run: Lasso_lr_0.01_sto_mom_False_init_xavier => CV R2: -245.6581\n",
      "🏃 View run Lasso_lr_0.01_sto_mom_False_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/bb8453d38a754e0fa7510f6b2ec5ef14\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Lasso_lr_0.01_mini_mom_True_init_zero - Fold 0: MSE = 169.6041, R2 = -244.6400\n",
      "Run Lasso_lr_0.01_mini_mom_True_init_zero - Fold 1: MSE = 170.7243, R2 = -234.8059\n",
      "Run Lasso_lr_0.01_mini_mom_True_init_zero - Fold 2: MSE = 168.6160, R2 = -233.7110\n",
      "Run Lasso_lr_0.01_mini_mom_True_init_zero - Fold 3: MSE = 169.2550, R2 = -236.2200\n",
      "Run Lasso_lr_0.01_mini_mom_True_init_zero - Fold 4: MSE = 169.1675, R2 = -254.9999\n",
      "Run Lasso_lr_0.01_mini_mom_True_init_zero - Average CV MSE: 169.4734, Average CV R2: -240.8754\n",
      "Completed run: Lasso_lr_0.01_mini_mom_True_init_zero => CV R2: -240.8754\n",
      "🏃 View run Lasso_lr_0.01_mini_mom_True_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/a95847b140a34767aaa5b2a283e68b6c\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Lasso_lr_0.01_mini_mom_True_init_xavier - Fold 0: MSE = 169.0031, R2 = -243.7695\n",
      "Run Lasso_lr_0.01_mini_mom_True_init_xavier - Fold 1: MSE = 168.5498, R2 = -231.8026\n",
      "Run Lasso_lr_0.01_mini_mom_True_init_xavier - Fold 2: MSE = 169.4030, R2 = -234.8065\n",
      "Run Lasso_lr_0.01_mini_mom_True_init_xavier - Fold 3: MSE = 169.0706, R2 = -235.9615\n",
      "Run Lasso_lr_0.01_mini_mom_True_init_xavier - Fold 4: MSE = 169.8463, R2 = -256.0271\n",
      "Run Lasso_lr_0.01_mini_mom_True_init_xavier - Average CV MSE: 169.1746, Average CV R2: -240.4734\n",
      "Completed run: Lasso_lr_0.01_mini_mom_True_init_xavier => CV R2: -240.4734\n",
      "🏃 View run Lasso_lr_0.01_mini_mom_True_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/feeccf1b93f649279480b30717359fb1\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Lasso_lr_0.01_mini_mom_False_init_zero - Fold 0: MSE = 169.1726, R2 = -244.0150\n",
      "Run Lasso_lr_0.01_mini_mom_False_init_zero - Fold 1: MSE = 168.5492, R2 = -231.8017\n",
      "Run Lasso_lr_0.01_mini_mom_False_init_zero - Fold 2: MSE = 168.6965, R2 = -233.8230\n",
      "Run Lasso_lr_0.01_mini_mom_False_init_zero - Fold 3: MSE = 168.9249, R2 = -235.7574\n",
      "Run Lasso_lr_0.01_mini_mom_False_init_zero - Fold 4: MSE = 169.0711, R2 = -254.8540\n",
      "Run Lasso_lr_0.01_mini_mom_False_init_zero - Average CV MSE: 168.8829, Average CV R2: -240.0502\n",
      "Completed run: Lasso_lr_0.01_mini_mom_False_init_zero => CV R2: -240.0502\n",
      "🏃 View run Lasso_lr_0.01_mini_mom_False_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/904a8ed94cdb442f9bd3c08097464462\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Lasso_lr_0.01_mini_mom_False_init_xavier - Fold 0: MSE = 169.1340, R2 = -243.9591\n",
      "Run Lasso_lr_0.01_mini_mom_False_init_xavier - Fold 1: MSE = 168.4615, R2 = -231.6806\n",
      "Run Lasso_lr_0.01_mini_mom_False_init_xavier - Fold 2: MSE = 168.6836, R2 = -233.8050\n",
      "Run Lasso_lr_0.01_mini_mom_False_init_xavier - Fold 3: MSE = 168.8282, R2 = -235.6218\n",
      "Run Lasso_lr_0.01_mini_mom_False_init_xavier - Fold 4: MSE = 169.0922, R2 = -254.8860\n",
      "Run Lasso_lr_0.01_mini_mom_False_init_xavier - Average CV MSE: 168.8399, Average CV R2: -239.9905\n",
      "Completed run: Lasso_lr_0.01_mini_mom_False_init_xavier => CV R2: -239.9905\n",
      "🏃 View run Lasso_lr_0.01_mini_mom_False_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/3ad2620c16fa4d6c8a08b14dd9048ad6\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Lasso_lr_0.01_batch_mom_True_init_zero - Fold 0: MSE = 168.8091, R2 = -243.4885\n",
      "Run Lasso_lr_0.01_batch_mom_True_init_zero - Fold 1: MSE = 168.5102, R2 = -231.7479\n",
      "Run Lasso_lr_0.01_batch_mom_True_init_zero - Fold 2: MSE = 168.6528, R2 = -233.7622\n",
      "Run Lasso_lr_0.01_batch_mom_True_init_zero - Fold 3: MSE = 168.9335, R2 = -235.7694\n",
      "Run Lasso_lr_0.01_batch_mom_True_init_zero - Fold 4: MSE = 168.9219, R2 = -254.6281\n",
      "Run Lasso_lr_0.01_batch_mom_True_init_zero - Average CV MSE: 168.7655, Average CV R2: -239.8792\n",
      "Completed run: Lasso_lr_0.01_batch_mom_True_init_zero => CV R2: -239.8792\n",
      "🏃 View run Lasso_lr_0.01_batch_mom_True_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/86400dc5195440658bada9d8976bfffa\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Lasso_lr_0.01_batch_mom_True_init_xavier - Fold 0: MSE = 168.6211, R2 = -243.2163\n",
      "Run Lasso_lr_0.01_batch_mom_True_init_xavier - Fold 1: MSE = 168.3616, R2 = -231.5427\n",
      "Run Lasso_lr_0.01_batch_mom_True_init_xavier - Fold 2: MSE = 168.4405, R2 = -233.4667\n",
      "Run Lasso_lr_0.01_batch_mom_True_init_xavier - Fold 3: MSE = 168.9109, R2 = -235.7377\n",
      "Run Lasso_lr_0.01_batch_mom_True_init_xavier - Fold 4: MSE = 168.8519, R2 = -254.5223\n",
      "Run Lasso_lr_0.01_batch_mom_True_init_xavier - Average CV MSE: 168.6372, Average CV R2: -239.6971\n",
      "Completed run: Lasso_lr_0.01_batch_mom_True_init_xavier => CV R2: -239.6971\n",
      "🏃 View run Lasso_lr_0.01_batch_mom_True_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/effad59a23b84ed1adef63dfa3111c91\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Lasso_lr_0.01_batch_mom_False_init_zero - Fold 0: MSE = 168.8084, R2 = -243.4875\n",
      "Run Lasso_lr_0.01_batch_mom_False_init_zero - Fold 1: MSE = 168.8151, R2 = -232.1690\n",
      "Run Lasso_lr_0.01_batch_mom_False_init_zero - Fold 2: MSE = 168.8480, R2 = -234.0340\n",
      "Run Lasso_lr_0.01_batch_mom_False_init_zero - Fold 3: MSE = 168.9008, R2 = -235.7236\n",
      "Run Lasso_lr_0.01_batch_mom_False_init_zero - Fold 4: MSE = 169.1662, R2 = -254.9979\n",
      "Run Lasso_lr_0.01_batch_mom_False_init_zero - Average CV MSE: 168.9077, Average CV R2: -240.0824\n",
      "Completed run: Lasso_lr_0.01_batch_mom_False_init_zero => CV R2: -240.0824\n",
      "🏃 View run Lasso_lr_0.01_batch_mom_False_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/803b704fc08c4e1ab83212ef7784b33c\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Lasso_lr_0.01_batch_mom_False_init_xavier - Fold 0: MSE = 168.9102, R2 = -243.6350\n",
      "Run Lasso_lr_0.01_batch_mom_False_init_xavier - Fold 1: MSE = 168.6137, R2 = -231.8908\n",
      "Run Lasso_lr_0.01_batch_mom_False_init_xavier - Fold 2: MSE = 168.7782, R2 = -233.9368\n",
      "Run Lasso_lr_0.01_batch_mom_False_init_xavier - Fold 3: MSE = 169.1662, R2 = -236.0955\n",
      "Run Lasso_lr_0.01_batch_mom_False_init_xavier - Fold 4: MSE = 169.0799, R2 = -254.8672\n",
      "Run Lasso_lr_0.01_batch_mom_False_init_xavier - Average CV MSE: 168.9096, Average CV R2: -240.0850\n",
      "Completed run: Lasso_lr_0.01_batch_mom_False_init_xavier => CV R2: -240.0850\n",
      "🏃 View run Lasso_lr_0.01_batch_mom_False_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/27af61713cbc433b804ed6754e1dc52d\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Lasso_lr_0.001_sto_mom_True_init_zero - Fold 0: MSE = 174.3511, R2 = -251.5151\n",
      "Run Lasso_lr_0.001_sto_mom_True_init_zero - Fold 1: MSE = 172.9674, R2 = -237.9041\n",
      "Run Lasso_lr_0.001_sto_mom_True_init_zero - Fold 2: MSE = 177.9341, R2 = -246.6816\n",
      "Run Lasso_lr_0.001_sto_mom_True_init_zero - Fold 3: MSE = 172.1294, R2 = -240.2486\n",
      "Run Lasso_lr_0.001_sto_mom_True_init_zero - Fold 4: MSE = 170.8578, R2 = -257.5578\n",
      "Run Lasso_lr_0.001_sto_mom_True_init_zero - Average CV MSE: 173.6479, Average CV R2: -246.7814\n",
      "Completed run: Lasso_lr_0.001_sto_mom_True_init_zero => CV R2: -246.7814\n",
      "🏃 View run Lasso_lr_0.001_sto_mom_True_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/2be04eedffff47e28b617180ef78348d\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Lasso_lr_0.001_sto_mom_True_init_xavier - Fold 0: MSE = 169.4135, R2 = -244.3639\n",
      "Run Lasso_lr_0.001_sto_mom_True_init_xavier - Fold 1: MSE = 169.2773, R2 = -232.8074\n",
      "Run Lasso_lr_0.001_sto_mom_True_init_xavier - Fold 2: MSE = 183.5194, R2 = -254.4563\n",
      "Run Lasso_lr_0.001_sto_mom_True_init_xavier - Fold 3: MSE = 177.4941, R2 = -247.7675\n",
      "Run Lasso_lr_0.001_sto_mom_True_init_xavier - Fold 4: MSE = 174.3977, R2 = -262.9146\n",
      "Run Lasso_lr_0.001_sto_mom_True_init_xavier - Average CV MSE: 174.8204, Average CV R2: -248.4620\n",
      "Completed run: Lasso_lr_0.001_sto_mom_True_init_xavier => CV R2: -248.4620\n",
      "🏃 View run Lasso_lr_0.001_sto_mom_True_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/a9ec7ea394624869bcefd5d1c40d967f\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Lasso_lr_0.001_sto_mom_False_init_zero - Fold 0: MSE = 169.6132, R2 = -244.6531\n",
      "Run Lasso_lr_0.001_sto_mom_False_init_zero - Fold 1: MSE = 168.5312, R2 = -231.7769\n",
      "Run Lasso_lr_0.001_sto_mom_False_init_zero - Fold 2: MSE = 168.7121, R2 = -233.8448\n",
      "Run Lasso_lr_0.001_sto_mom_False_init_zero - Fold 3: MSE = 169.2267, R2 = -236.1803\n",
      "Run Lasso_lr_0.001_sto_mom_False_init_zero - Fold 4: MSE = 169.5684, R2 = -255.6065\n",
      "Run Lasso_lr_0.001_sto_mom_False_init_zero - Average CV MSE: 169.1303, Average CV R2: -240.4123\n",
      "Completed run: Lasso_lr_0.001_sto_mom_False_init_zero => CV R2: -240.4123\n",
      "🏃 View run Lasso_lr_0.001_sto_mom_False_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/ea7071c0e0ff49b2a2c73324453d357f\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Lasso_lr_0.001_sto_mom_False_init_xavier - Fold 0: MSE = 168.9065, R2 = -243.6296\n",
      "Run Lasso_lr_0.001_sto_mom_False_init_xavier - Fold 1: MSE = 168.5813, R2 = -231.8461\n",
      "Run Lasso_lr_0.001_sto_mom_False_init_xavier - Fold 2: MSE = 168.9544, R2 = -234.1820\n",
      "Run Lasso_lr_0.001_sto_mom_False_init_xavier - Fold 3: MSE = 169.0564, R2 = -235.9416\n",
      "Run Lasso_lr_0.001_sto_mom_False_init_xavier - Fold 4: MSE = 169.2569, R2 = -255.1351\n",
      "Run Lasso_lr_0.001_sto_mom_False_init_xavier - Average CV MSE: 168.9511, Average CV R2: -240.1469\n",
      "Completed run: Lasso_lr_0.001_sto_mom_False_init_xavier => CV R2: -240.1469\n",
      "🏃 View run Lasso_lr_0.001_sto_mom_False_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/25ff9cd2f42546d1ac1206eb6acae084\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Lasso_lr_0.001_mini_mom_True_init_zero - Fold 0: MSE = 169.1709, R2 = -244.0126\n",
      "Run Lasso_lr_0.001_mini_mom_True_init_zero - Fold 1: MSE = 168.4581, R2 = -231.6759\n",
      "Run Lasso_lr_0.001_mini_mom_True_init_zero - Fold 2: MSE = 168.7325, R2 = -233.8732\n",
      "Run Lasso_lr_0.001_mini_mom_True_init_zero - Fold 3: MSE = 168.8420, R2 = -235.6411\n",
      "Run Lasso_lr_0.001_mini_mom_True_init_zero - Fold 4: MSE = 169.0708, R2 = -254.8535\n",
      "Run Lasso_lr_0.001_mini_mom_True_init_zero - Average CV MSE: 168.8549, Average CV R2: -240.0113\n",
      "Completed run: Lasso_lr_0.001_mini_mom_True_init_zero => CV R2: -240.0113\n",
      "🏃 View run Lasso_lr_0.001_mini_mom_True_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/d17af6e5e289415980dd0e73eebb37e5\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Lasso_lr_0.001_mini_mom_True_init_xavier - Fold 0: MSE = 169.1290, R2 = -243.9519\n",
      "Run Lasso_lr_0.001_mini_mom_True_init_xavier - Fold 1: MSE = 168.6195, R2 = -231.8988\n",
      "Run Lasso_lr_0.001_mini_mom_True_init_xavier - Fold 2: MSE = 168.6377, R2 = -233.7413\n",
      "Run Lasso_lr_0.001_mini_mom_True_init_xavier - Fold 3: MSE = 168.8730, R2 = -235.6846\n",
      "Run Lasso_lr_0.001_mini_mom_True_init_xavier - Fold 4: MSE = 169.1009, R2 = -254.8991\n",
      "Run Lasso_lr_0.001_mini_mom_True_init_xavier - Average CV MSE: 168.8720, Average CV R2: -240.0351\n",
      "Completed run: Lasso_lr_0.001_mini_mom_True_init_xavier => CV R2: -240.0351\n",
      "🏃 View run Lasso_lr_0.001_mini_mom_True_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/0f70937c07994d469f3294afedd36de7\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Lasso_lr_0.001_mini_mom_False_init_zero - Fold 0: MSE = 169.1674, R2 = -244.0074\n",
      "Run Lasso_lr_0.001_mini_mom_False_init_zero - Fold 1: MSE = 168.6310, R2 = -231.9146\n",
      "Run Lasso_lr_0.001_mini_mom_False_init_zero - Fold 2: MSE = 168.7532, R2 = -233.9020\n",
      "Run Lasso_lr_0.001_mini_mom_False_init_zero - Fold 3: MSE = 168.8682, R2 = -235.6778\n",
      "Run Lasso_lr_0.001_mini_mom_False_init_zero - Fold 4: MSE = 169.0610, R2 = -254.8387\n",
      "Run Lasso_lr_0.001_mini_mom_False_init_zero - Average CV MSE: 168.8961, Average CV R2: -240.0681\n",
      "Completed run: Lasso_lr_0.001_mini_mom_False_init_zero => CV R2: -240.0681\n",
      "🏃 View run Lasso_lr_0.001_mini_mom_False_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/a640be58ecc54d8aa5246c9e8753ad99\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Lasso_lr_0.001_mini_mom_False_init_xavier - Fold 0: MSE = 169.1413, R2 = -243.9696\n",
      "Run Lasso_lr_0.001_mini_mom_False_init_xavier - Fold 1: MSE = 168.5525, R2 = -231.8062\n",
      "Run Lasso_lr_0.001_mini_mom_False_init_xavier - Fold 2: MSE = 168.7653, R2 = -233.9188\n",
      "Run Lasso_lr_0.001_mini_mom_False_init_xavier - Fold 3: MSE = 168.8369, R2 = -235.6339\n",
      "Run Lasso_lr_0.001_mini_mom_False_init_xavier - Fold 4: MSE = 169.0323, R2 = -254.7953\n",
      "Run Lasso_lr_0.001_mini_mom_False_init_xavier - Average CV MSE: 168.8656, Average CV R2: -240.0248\n",
      "Completed run: Lasso_lr_0.001_mini_mom_False_init_xavier => CV R2: -240.0248\n",
      "🏃 View run Lasso_lr_0.001_mini_mom_False_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/0016fa047dd04218b202779cc8cb157f\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Lasso_lr_0.001_batch_mom_True_init_zero - Fold 0: MSE = 168.8199, R2 = -243.5042\n",
      "Run Lasso_lr_0.001_batch_mom_True_init_zero - Fold 1: MSE = 168.8234, R2 = -232.1804\n",
      "Run Lasso_lr_0.001_batch_mom_True_init_zero - Fold 2: MSE = 168.8450, R2 = -234.0298\n",
      "Run Lasso_lr_0.001_batch_mom_True_init_zero - Fold 3: MSE = 168.8941, R2 = -235.7141\n",
      "Run Lasso_lr_0.001_batch_mom_True_init_zero - Fold 4: MSE = 169.1657, R2 = -254.9971\n",
      "Run Lasso_lr_0.001_batch_mom_True_init_zero - Average CV MSE: 168.9096, Average CV R2: -240.0851\n",
      "Completed run: Lasso_lr_0.001_batch_mom_True_init_zero => CV R2: -240.0851\n",
      "🏃 View run Lasso_lr_0.001_batch_mom_True_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/c5c0726ac77145678c17861c67d651f7\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Lasso_lr_0.001_batch_mom_True_init_xavier - Fold 0: MSE = 168.9117, R2 = -243.6372\n",
      "Run Lasso_lr_0.001_batch_mom_True_init_xavier - Fold 1: MSE = 168.5965, R2 = -231.8670\n",
      "Run Lasso_lr_0.001_batch_mom_True_init_xavier - Fold 2: MSE = 168.6647, R2 = -233.7788\n",
      "Run Lasso_lr_0.001_batch_mom_True_init_xavier - Fold 3: MSE = 169.0814, R2 = -235.9766\n",
      "Run Lasso_lr_0.001_batch_mom_True_init_xavier - Fold 4: MSE = 169.3385, R2 = -255.2586\n",
      "Run Lasso_lr_0.001_batch_mom_True_init_xavier - Average CV MSE: 168.9186, Average CV R2: -240.1036\n",
      "Completed run: Lasso_lr_0.001_batch_mom_True_init_xavier => CV R2: -240.1036\n",
      "🏃 View run Lasso_lr_0.001_batch_mom_True_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/81b16057d57c45e0963cc94c9a40b436\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Lasso_lr_0.001_batch_mom_False_init_zero - Fold 0: MSE = 168.8203, R2 = -243.5048\n",
      "Run Lasso_lr_0.001_batch_mom_False_init_zero - Fold 1: MSE = 169.2678, R2 = -232.7942\n",
      "Run Lasso_lr_0.001_batch_mom_False_init_zero - Fold 2: MSE = 169.2351, R2 = -234.5728\n",
      "Run Lasso_lr_0.001_batch_mom_False_init_zero - Fold 3: MSE = 169.2271, R2 = -236.1808\n",
      "Run Lasso_lr_0.001_batch_mom_False_init_zero - Fold 4: MSE = 169.5864, R2 = -255.6338\n",
      "Run Lasso_lr_0.001_batch_mom_False_init_zero - Average CV MSE: 169.2273, Average CV R2: -240.5373\n",
      "Completed run: Lasso_lr_0.001_batch_mom_False_init_zero => CV R2: -240.5373\n",
      "🏃 View run Lasso_lr_0.001_batch_mom_False_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/0b398b7f0a8d4dccb6c0772850464843\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Lasso_lr_0.001_batch_mom_False_init_xavier - Fold 0: MSE = 168.7573, R2 = -243.4136\n",
      "Run Lasso_lr_0.001_batch_mom_False_init_xavier - Fold 1: MSE = 170.6748, R2 = -234.7376\n",
      "Run Lasso_lr_0.001_batch_mom_False_init_xavier - Fold 2: MSE = 169.1566, R2 = -234.4636\n",
      "Run Lasso_lr_0.001_batch_mom_False_init_xavier - Fold 3: MSE = 169.4509, R2 = -236.4945\n",
      "Run Lasso_lr_0.001_batch_mom_False_init_xavier - Fold 4: MSE = 169.5524, R2 = -255.5823\n",
      "Run Lasso_lr_0.001_batch_mom_False_init_xavier - Average CV MSE: 169.5184, Average CV R2: -240.9383\n",
      "Completed run: Lasso_lr_0.001_batch_mom_False_init_xavier => CV R2: -240.9383\n",
      "🏃 View run Lasso_lr_0.001_batch_mom_False_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/12e176c9f8744debb8d2899fb2467573\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Lasso_lr_0.0001_sto_mom_True_init_zero - Fold 0: MSE = 170.2020, R2 = -245.5059\n",
      "Run Lasso_lr_0.0001_sto_mom_True_init_zero - Fold 1: MSE = 168.8296, R2 = -232.1890\n",
      "Run Lasso_lr_0.0001_sto_mom_True_init_zero - Fold 2: MSE = 169.3204, R2 = -234.6915\n",
      "Run Lasso_lr_0.0001_sto_mom_True_init_zero - Fold 3: MSE = 169.5698, R2 = -236.6612\n",
      "Run Lasso_lr_0.0001_sto_mom_True_init_zero - Fold 4: MSE = 169.4754, R2 = -255.4658\n",
      "Run Lasso_lr_0.0001_sto_mom_True_init_zero - Average CV MSE: 169.4794, Average CV R2: -240.9027\n",
      "Completed run: Lasso_lr_0.0001_sto_mom_True_init_zero => CV R2: -240.9027\n",
      "🏃 View run Lasso_lr_0.0001_sto_mom_True_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/c077292b6ef04934a4f080072252bed2\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Lasso_lr_0.0001_sto_mom_True_init_xavier - Fold 0: MSE = 168.9666, R2 = -243.7167\n",
      "Run Lasso_lr_0.0001_sto_mom_True_init_xavier - Fold 1: MSE = 169.1277, R2 = -232.6007\n",
      "Run Lasso_lr_0.0001_sto_mom_True_init_xavier - Fold 2: MSE = 168.8870, R2 = -234.0883\n",
      "Run Lasso_lr_0.0001_sto_mom_True_init_xavier - Fold 3: MSE = 168.6841, R2 = -235.4198\n",
      "Run Lasso_lr_0.0001_sto_mom_True_init_xavier - Fold 4: MSE = 169.6554, R2 = -255.7383\n",
      "Run Lasso_lr_0.0001_sto_mom_True_init_xavier - Average CV MSE: 169.0642, Average CV R2: -240.3127\n",
      "Completed run: Lasso_lr_0.0001_sto_mom_True_init_xavier => CV R2: -240.3127\n",
      "🏃 View run Lasso_lr_0.0001_sto_mom_True_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/e6649e43d94e4a9991f8f0e4bf2991f1\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Lasso_lr_0.0001_sto_mom_False_init_zero - Fold 0: MSE = 169.1585, R2 = -243.9946\n",
      "Run Lasso_lr_0.0001_sto_mom_False_init_zero - Fold 1: MSE = 168.5112, R2 = -231.7492\n",
      "Run Lasso_lr_0.0001_sto_mom_False_init_zero - Fold 2: MSE = 168.7344, R2 = -233.8757\n",
      "Run Lasso_lr_0.0001_sto_mom_False_init_zero - Fold 3: MSE = 168.8057, R2 = -235.5903\n",
      "Run Lasso_lr_0.0001_sto_mom_False_init_zero - Fold 4: MSE = 169.0422, R2 = -254.8103\n",
      "Run Lasso_lr_0.0001_sto_mom_False_init_zero - Average CV MSE: 168.8504, Average CV R2: -240.0040\n",
      "Completed run: Lasso_lr_0.0001_sto_mom_False_init_zero => CV R2: -240.0040\n",
      "🏃 View run Lasso_lr_0.0001_sto_mom_False_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/a5ba5b7f80764509baf1afeadffff748\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Lasso_lr_0.0001_sto_mom_False_init_xavier - Fold 0: MSE = 169.1878, R2 = -244.0370\n",
      "Run Lasso_lr_0.0001_sto_mom_False_init_xavier - Fold 1: MSE = 168.5436, R2 = -231.7939\n",
      "Run Lasso_lr_0.0001_sto_mom_False_init_xavier - Fold 2: MSE = 168.7619, R2 = -233.9141\n",
      "Run Lasso_lr_0.0001_sto_mom_False_init_xavier - Fold 3: MSE = 168.8404, R2 = -235.6389\n",
      "Run Lasso_lr_0.0001_sto_mom_False_init_xavier - Fold 4: MSE = 169.1119, R2 = -254.9157\n",
      "Run Lasso_lr_0.0001_sto_mom_False_init_xavier - Average CV MSE: 168.8891, Average CV R2: -240.0599\n",
      "Completed run: Lasso_lr_0.0001_sto_mom_False_init_xavier => CV R2: -240.0599\n",
      "🏃 View run Lasso_lr_0.0001_sto_mom_False_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/68c15e64558d40c594243aa18a5a1a16\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Lasso_lr_0.0001_mini_mom_True_init_zero - Fold 0: MSE = 169.1144, R2 = -243.9307\n",
      "Run Lasso_lr_0.0001_mini_mom_True_init_zero - Fold 1: MSE = 168.6645, R2 = -231.9610\n",
      "Run Lasso_lr_0.0001_mini_mom_True_init_zero - Fold 2: MSE = 168.7669, R2 = -233.9210\n",
      "Run Lasso_lr_0.0001_mini_mom_True_init_zero - Fold 3: MSE = 168.8566, R2 = -235.6616\n",
      "Run Lasso_lr_0.0001_mini_mom_True_init_zero - Fold 4: MSE = 169.0633, R2 = -254.8421\n",
      "Run Lasso_lr_0.0001_mini_mom_True_init_zero - Average CV MSE: 168.8931, Average CV R2: -240.0633\n",
      "Completed run: Lasso_lr_0.0001_mini_mom_True_init_zero => CV R2: -240.0633\n",
      "🏃 View run Lasso_lr_0.0001_mini_mom_True_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/3f1b15edff94441e96c422a9fb6533f9\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Lasso_lr_0.0001_mini_mom_True_init_xavier - Fold 0: MSE = 169.1860, R2 = -244.0344\n",
      "Run Lasso_lr_0.0001_mini_mom_True_init_xavier - Fold 1: MSE = 168.6146, R2 = -231.8920\n",
      "Run Lasso_lr_0.0001_mini_mom_True_init_xavier - Fold 2: MSE = 168.7567, R2 = -233.9069\n",
      "Run Lasso_lr_0.0001_mini_mom_True_init_xavier - Fold 3: MSE = 168.9231, R2 = -235.7547\n",
      "Run Lasso_lr_0.0001_mini_mom_True_init_xavier - Fold 4: MSE = 169.0711, R2 = -254.8540\n",
      "Run Lasso_lr_0.0001_mini_mom_True_init_xavier - Average CV MSE: 168.9103, Average CV R2: -240.0884\n",
      "Completed run: Lasso_lr_0.0001_mini_mom_True_init_xavier => CV R2: -240.0884\n",
      "🏃 View run Lasso_lr_0.0001_mini_mom_True_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/63761ab0c636415d9eebc3477fb3fd20\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Lasso_lr_0.0001_mini_mom_False_init_zero - Fold 0: MSE = 168.8092, R2 = -243.4887\n",
      "Run Lasso_lr_0.0001_mini_mom_False_init_zero - Fold 1: MSE = 168.8452, R2 = -232.2106\n",
      "Run Lasso_lr_0.0001_mini_mom_False_init_zero - Fold 2: MSE = 168.8700, R2 = -234.0645\n",
      "Run Lasso_lr_0.0001_mini_mom_False_init_zero - Fold 3: MSE = 168.9082, R2 = -235.7339\n",
      "Run Lasso_lr_0.0001_mini_mom_False_init_zero - Fold 4: MSE = 169.1905, R2 = -255.0346\n",
      "Run Lasso_lr_0.0001_mini_mom_False_init_zero - Average CV MSE: 168.9246, Average CV R2: -240.1065\n",
      "Completed run: Lasso_lr_0.0001_mini_mom_False_init_zero => CV R2: -240.1065\n",
      "🏃 View run Lasso_lr_0.0001_mini_mom_False_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/097667a291984fcf81443e42f2cfe420\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Lasso_lr_0.0001_mini_mom_False_init_xavier - Fold 0: MSE = 168.9184, R2 = -243.6469\n",
      "Run Lasso_lr_0.0001_mini_mom_False_init_xavier - Fold 1: MSE = 168.9140, R2 = -232.3056\n",
      "Run Lasso_lr_0.0001_mini_mom_False_init_xavier - Fold 2: MSE = 168.7243, R2 = -233.8617\n",
      "Run Lasso_lr_0.0001_mini_mom_False_init_xavier - Fold 3: MSE = 168.6757, R2 = -235.4080\n",
      "Run Lasso_lr_0.0001_mini_mom_False_init_xavier - Fold 4: MSE = 168.9090, R2 = -254.6086\n",
      "Run Lasso_lr_0.0001_mini_mom_False_init_xavier - Average CV MSE: 168.8283, Average CV R2: -239.9662\n",
      "Completed run: Lasso_lr_0.0001_mini_mom_False_init_xavier => CV R2: -239.9662\n",
      "🏃 View run Lasso_lr_0.0001_mini_mom_False_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/d06420866ca1470d8459757b752be197\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Lasso_lr_0.0001_batch_mom_True_init_zero - Fold 0: MSE = 168.8210, R2 = -243.5058\n",
      "Run Lasso_lr_0.0001_batch_mom_True_init_zero - Fold 1: MSE = 169.3702, R2 = -232.9357\n",
      "Run Lasso_lr_0.0001_batch_mom_True_init_zero - Fold 2: MSE = 169.3304, R2 = -234.7055\n",
      "Run Lasso_lr_0.0001_batch_mom_True_init_zero - Fold 3: MSE = 169.2338, R2 = -236.1903\n",
      "Run Lasso_lr_0.0001_batch_mom_True_init_zero - Fold 4: MSE = 169.6854, R2 = -255.7836\n",
      "Run Lasso_lr_0.0001_batch_mom_True_init_zero - Average CV MSE: 169.2882, Average CV R2: -240.6242\n",
      "Completed run: Lasso_lr_0.0001_batch_mom_True_init_zero => CV R2: -240.6242\n",
      "🏃 View run Lasso_lr_0.0001_batch_mom_True_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/9f8774574f8a40a4a9ffa5b4daf9f7b8\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Lasso_lr_0.0001_batch_mom_True_init_xavier - Fold 0: MSE = 169.1569, R2 = -243.9923\n",
      "Run Lasso_lr_0.0001_batch_mom_True_init_xavier - Fold 1: MSE = 170.3961, R2 = -234.3527\n",
      "Run Lasso_lr_0.0001_batch_mom_True_init_xavier - Fold 2: MSE = 169.1854, R2 = -234.5035\n",
      "Run Lasso_lr_0.0001_batch_mom_True_init_xavier - Fold 3: MSE = 169.1615, R2 = -236.0889\n",
      "Run Lasso_lr_0.0001_batch_mom_True_init_xavier - Fold 4: MSE = 169.6811, R2 = -255.7771\n",
      "Run Lasso_lr_0.0001_batch_mom_True_init_xavier - Average CV MSE: 169.5162, Average CV R2: -240.9429\n",
      "Completed run: Lasso_lr_0.0001_batch_mom_True_init_xavier => CV R2: -240.9429\n",
      "🏃 View run Lasso_lr_0.0001_batch_mom_True_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/df701dba311d4577adcc0097a5bbc3b1\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Lasso_lr_0.0001_batch_mom_False_init_zero - Fold 0: MSE = 168.8211, R2 = -243.5059\n",
      "Run Lasso_lr_0.0001_batch_mom_False_init_zero - Fold 1: MSE = 169.3705, R2 = -232.9361\n",
      "Run Lasso_lr_0.0001_batch_mom_False_init_zero - Fold 2: MSE = 169.3307, R2 = -234.7058\n",
      "Run Lasso_lr_0.0001_batch_mom_False_init_zero - Fold 3: MSE = 169.2340, R2 = -236.1906\n",
      "Run Lasso_lr_0.0001_batch_mom_False_init_zero - Fold 4: MSE = 169.6857, R2 = -255.7840\n",
      "Run Lasso_lr_0.0001_batch_mom_False_init_zero - Average CV MSE: 169.2884, Average CV R2: -240.6245\n",
      "Completed run: Lasso_lr_0.0001_batch_mom_False_init_zero => CV R2: -240.6245\n",
      "🏃 View run Lasso_lr_0.0001_batch_mom_False_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/90f9701b017547f9891aee0e93745286\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Lasso_lr_0.0001_batch_mom_False_init_xavier - Fold 0: MSE = 168.6935, R2 = -243.3210\n",
      "Run Lasso_lr_0.0001_batch_mom_False_init_xavier - Fold 1: MSE = 169.8538, R2 = -233.6037\n",
      "Run Lasso_lr_0.0001_batch_mom_False_init_xavier - Fold 2: MSE = 169.8488, R2 = -235.4271\n",
      "Run Lasso_lr_0.0001_batch_mom_False_init_xavier - Fold 3: MSE = 169.8791, R2 = -237.0946\n",
      "Run Lasso_lr_0.0001_batch_mom_False_init_xavier - Fold 4: MSE = 170.1809, R2 = -256.5334\n",
      "Run Lasso_lr_0.0001_batch_mom_False_init_xavier - Average CV MSE: 169.6912, Average CV R2: -241.1960\n",
      "Completed run: Lasso_lr_0.0001_batch_mom_False_init_xavier => CV R2: -241.1960\n",
      "🏃 View run Lasso_lr_0.0001_batch_mom_False_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/c8bd23a0f8b74abc9e151340101c93ae\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Ridge_lr_0.01_sto_mom_True_init_zero - Fold 0: MSE = 451.3248, R2 = -652.6599\n",
      "Run Ridge_lr_0.01_sto_mom_True_init_zero - Fold 1: MSE = 419.8094, R2 = -578.8447\n",
      "Run Ridge_lr_0.01_sto_mom_True_init_zero - Fold 2: MSE = 271.9226, R2 = -377.5123\n",
      "Run Ridge_lr_0.01_sto_mom_True_init_zero - Fold 3: MSE = 214.8217, R2 = -300.0842\n",
      "Run Ridge_lr_0.01_sto_mom_True_init_zero - Fold 4: MSE = 243.5442, R2 = -367.5535\n",
      "Run Ridge_lr_0.01_sto_mom_True_init_zero - Average CV MSE: 320.2846, Average CV R2: -455.3309\n",
      "Completed run: Ridge_lr_0.01_sto_mom_True_init_zero => CV R2: -455.3309\n",
      "🏃 View run Ridge_lr_0.01_sto_mom_True_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/3e4be7605c194e669f81fb541ac964ff\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Ridge_lr_0.01_sto_mom_True_init_xavier - Fold 0: MSE = 205.6136, R2 = -296.7930\n",
      "Run Ridge_lr_0.01_sto_mom_True_init_xavier - Fold 1: MSE = 324.7037, R2 = -447.4838\n",
      "Run Ridge_lr_0.01_sto_mom_True_init_xavier - Fold 2: MSE = 281.4421, R2 = -390.7633\n",
      "Run Ridge_lr_0.01_sto_mom_True_init_xavier - Fold 3: MSE = 203.2989, R2 = -283.9343\n",
      "Run Ridge_lr_0.01_sto_mom_True_init_xavier - Fold 4: MSE = 225.3439, R2 = -340.0112\n",
      "Run Ridge_lr_0.01_sto_mom_True_init_xavier - Average CV MSE: 248.0804, Average CV R2: -351.7971\n",
      "Completed run: Ridge_lr_0.01_sto_mom_True_init_xavier => CV R2: -351.7971\n",
      "🏃 View run Ridge_lr_0.01_sto_mom_True_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/a8b3d2bb9ae14a4f87348a9507d64da1\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Ridge_lr_0.01_sto_mom_False_init_zero - Fold 0: MSE = 173.3433, R2 = -250.0555\n",
      "Run Ridge_lr_0.01_sto_mom_False_init_zero - Fold 1: MSE = 170.6667, R2 = -234.7264\n",
      "Run Ridge_lr_0.01_sto_mom_False_init_zero - Fold 2: MSE = 171.5674, R2 = -237.8193\n",
      "Run Ridge_lr_0.01_sto_mom_False_init_zero - Fold 3: MSE = 174.6488, R2 = -243.7797\n",
      "Run Ridge_lr_0.01_sto_mom_False_init_zero - Fold 4: MSE = 170.0116, R2 = -256.2772\n",
      "Run Ridge_lr_0.01_sto_mom_False_init_zero - Average CV MSE: 172.0476, Average CV R2: -244.5316\n",
      "Completed run: Ridge_lr_0.01_sto_mom_False_init_zero => CV R2: -244.5316\n",
      "🏃 View run Ridge_lr_0.01_sto_mom_False_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/a2aa6d83a4e84dfbabd18074cd46e64d\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Ridge_lr_0.01_sto_mom_False_init_xavier - Fold 0: MSE = 169.8210, R2 = -244.9540\n",
      "Run Ridge_lr_0.01_sto_mom_False_init_xavier - Fold 1: MSE = 170.9270, R2 = -235.0860\n",
      "Run Ridge_lr_0.01_sto_mom_False_init_xavier - Fold 2: MSE = 174.0246, R2 = -241.2397\n",
      "Run Ridge_lr_0.01_sto_mom_False_init_xavier - Fold 3: MSE = 182.5925, R2 = -254.9132\n",
      "Run Ridge_lr_0.01_sto_mom_False_init_xavier - Fold 4: MSE = 171.6426, R2 = -258.7454\n",
      "Run Ridge_lr_0.01_sto_mom_False_init_xavier - Average CV MSE: 173.8015, Average CV R2: -246.9876\n",
      "Completed run: Ridge_lr_0.01_sto_mom_False_init_xavier => CV R2: -246.9876\n",
      "🏃 View run Ridge_lr_0.01_sto_mom_False_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/0554adaf88c1429598ebdc460698e35d\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Ridge_lr_0.01_mini_mom_True_init_zero - Fold 0: MSE = 170.6347, R2 = -246.1325\n",
      "Run Ridge_lr_0.01_mini_mom_True_init_zero - Fold 1: MSE = 169.2599, R2 = -232.7834\n",
      "Run Ridge_lr_0.01_mini_mom_True_init_zero - Fold 2: MSE = 170.4042, R2 = -236.2001\n",
      "Run Ridge_lr_0.01_mini_mom_True_init_zero - Fold 3: MSE = 171.3040, R2 = -239.0918\n",
      "Run Ridge_lr_0.01_mini_mom_True_init_zero - Fold 4: MSE = 170.9979, R2 = -257.7697\n",
      "Run Ridge_lr_0.01_mini_mom_True_init_zero - Average CV MSE: 170.5201, Average CV R2: -242.3955\n",
      "Completed run: Ridge_lr_0.01_mini_mom_True_init_zero => CV R2: -242.3955\n",
      "🏃 View run Ridge_lr_0.01_mini_mom_True_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/bbe8c460ba28421c8bc59eccdf547a85\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Ridge_lr_0.01_mini_mom_True_init_xavier - Fold 0: MSE = 170.3486, R2 = -245.7183\n",
      "Run Ridge_lr_0.01_mini_mom_True_init_xavier - Fold 1: MSE = 169.2968, R2 = -232.8343\n",
      "Run Ridge_lr_0.01_mini_mom_True_init_xavier - Fold 2: MSE = 168.3442, R2 = -233.3327\n",
      "Run Ridge_lr_0.01_mini_mom_True_init_xavier - Fold 3: MSE = 171.2238, R2 = -238.9794\n",
      "Run Ridge_lr_0.01_mini_mom_True_init_xavier - Fold 4: MSE = 169.5809, R2 = -255.6255\n",
      "Run Ridge_lr_0.01_mini_mom_True_init_xavier - Average CV MSE: 169.7589, Average CV R2: -241.2980\n",
      "Completed run: Ridge_lr_0.01_mini_mom_True_init_xavier => CV R2: -241.2980\n",
      "🏃 View run Ridge_lr_0.01_mini_mom_True_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/55f670099e3041fe9578314e28d4d673\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Ridge_lr_0.01_mini_mom_False_init_zero - Fold 0: MSE = 169.5822, R2 = -244.6082\n",
      "Run Ridge_lr_0.01_mini_mom_False_init_zero - Fold 1: MSE = 168.6204, R2 = -231.9001\n",
      "Run Ridge_lr_0.01_mini_mom_False_init_zero - Fold 2: MSE = 168.7116, R2 = -233.8441\n",
      "Run Ridge_lr_0.01_mini_mom_False_init_zero - Fold 3: MSE = 168.9587, R2 = -235.8047\n",
      "Run Ridge_lr_0.01_mini_mom_False_init_zero - Fold 4: MSE = 168.9789, R2 = -254.7144\n",
      "Run Ridge_lr_0.01_mini_mom_False_init_zero - Average CV MSE: 168.9704, Average CV R2: -240.1743\n",
      "Completed run: Ridge_lr_0.01_mini_mom_False_init_zero => CV R2: -240.1743\n",
      "🏃 View run Ridge_lr_0.01_mini_mom_False_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/e0b111fb413b48c0bef85353a2569758\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Ridge_lr_0.01_mini_mom_False_init_xavier - Fold 0: MSE = 169.4744, R2 = -244.4520\n",
      "Run Ridge_lr_0.01_mini_mom_False_init_xavier - Fold 1: MSE = 168.5619, R2 = -231.8192\n",
      "Run Ridge_lr_0.01_mini_mom_False_init_xavier - Fold 2: MSE = 168.6889, R2 = -233.8125\n",
      "Run Ridge_lr_0.01_mini_mom_False_init_xavier - Fold 3: MSE = 168.9194, R2 = -235.7495\n",
      "Run Ridge_lr_0.01_mini_mom_False_init_xavier - Fold 4: MSE = 168.9540, R2 = -254.6768\n",
      "Run Ridge_lr_0.01_mini_mom_False_init_xavier - Average CV MSE: 168.9197, Average CV R2: -240.1020\n",
      "Completed run: Ridge_lr_0.01_mini_mom_False_init_xavier => CV R2: -240.1020\n",
      "🏃 View run Ridge_lr_0.01_mini_mom_False_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/4e65bc9f1a444e039f17427632395cc2\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Ridge_lr_0.01_batch_mom_True_init_zero - Fold 0: MSE = 169.2144, R2 = -244.0755\n",
      "Run Ridge_lr_0.01_batch_mom_True_init_zero - Fold 1: MSE = 168.4415, R2 = -231.6529\n",
      "Run Ridge_lr_0.01_batch_mom_True_init_zero - Fold 2: MSE = 168.5491, R2 = -233.6178\n",
      "Run Ridge_lr_0.01_batch_mom_True_init_zero - Fold 3: MSE = 168.9823, R2 = -235.8378\n",
      "Run Ridge_lr_0.01_batch_mom_True_init_zero - Fold 4: MSE = 168.8626, R2 = -254.5384\n",
      "Run Ridge_lr_0.01_batch_mom_True_init_zero - Average CV MSE: 168.8100, Average CV R2: -239.9445\n",
      "Completed run: Ridge_lr_0.01_batch_mom_True_init_zero => CV R2: -239.9445\n",
      "🏃 View run Ridge_lr_0.01_batch_mom_True_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/74da4015f9be41d3a908230715016f6a\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Ridge_lr_0.01_batch_mom_True_init_xavier - Fold 0: MSE = 170.1996, R2 = -245.5024\n",
      "Run Ridge_lr_0.01_batch_mom_True_init_xavier - Fold 1: MSE = 168.3786, R2 = -231.5661\n",
      "Run Ridge_lr_0.01_batch_mom_True_init_xavier - Fold 2: MSE = 168.6453, R2 = -233.7517\n",
      "Run Ridge_lr_0.01_batch_mom_True_init_xavier - Fold 3: MSE = 168.5279, R2 = -235.2009\n",
      "Run Ridge_lr_0.01_batch_mom_True_init_xavier - Fold 4: MSE = 168.8673, R2 = -254.5456\n",
      "Run Ridge_lr_0.01_batch_mom_True_init_xavier - Average CV MSE: 168.9237, Average CV R2: -240.1134\n",
      "Completed run: Ridge_lr_0.01_batch_mom_True_init_xavier => CV R2: -240.1134\n",
      "🏃 View run Ridge_lr_0.01_batch_mom_True_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/8d64a92d5b7a4e26bf894bd9d4c4397a\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Ridge_lr_0.01_batch_mom_False_init_zero - Fold 0: MSE = 168.8096, R2 = -243.4893\n",
      "Run Ridge_lr_0.01_batch_mom_False_init_zero - Fold 1: MSE = 168.7133, R2 = -232.0284\n",
      "Run Ridge_lr_0.01_batch_mom_False_init_zero - Fold 2: MSE = 168.7319, R2 = -233.8723\n",
      "Run Ridge_lr_0.01_batch_mom_False_init_zero - Fold 3: MSE = 168.8544, R2 = -235.6586\n",
      "Run Ridge_lr_0.01_batch_mom_False_init_zero - Fold 4: MSE = 169.0741, R2 = -254.8586\n",
      "Run Ridge_lr_0.01_batch_mom_False_init_zero - Average CV MSE: 168.8367, Average CV R2: -239.9814\n",
      "Completed run: Ridge_lr_0.01_batch_mom_False_init_zero => CV R2: -239.9814\n",
      "🏃 View run Ridge_lr_0.01_batch_mom_False_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/b8f18d3031b7438b8e3f29ccfd22aff2\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Ridge_lr_0.01_batch_mom_False_init_xavier - Fold 0: MSE = 168.6498, R2 = -243.2579\n",
      "Run Ridge_lr_0.01_batch_mom_False_init_xavier - Fold 1: MSE = 168.7386, R2 = -232.0633\n",
      "Run Ridge_lr_0.01_batch_mom_False_init_xavier - Fold 2: MSE = 168.6243, R2 = -233.7226\n",
      "Run Ridge_lr_0.01_batch_mom_False_init_xavier - Fold 3: MSE = 168.8859, R2 = -235.7026\n",
      "Run Ridge_lr_0.01_batch_mom_False_init_xavier - Fold 4: MSE = 169.0493, R2 = -254.8210\n",
      "Run Ridge_lr_0.01_batch_mom_False_init_xavier - Average CV MSE: 168.7896, Average CV R2: -239.9135\n",
      "Completed run: Ridge_lr_0.01_batch_mom_False_init_xavier => CV R2: -239.9135\n",
      "🏃 View run Ridge_lr_0.01_batch_mom_False_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/349405b3d89b4394b02ef4e185dfe30c\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Ridge_lr_0.001_sto_mom_True_init_zero - Fold 0: MSE = 178.1753, R2 = -257.0537\n",
      "Run Ridge_lr_0.001_sto_mom_True_init_zero - Fold 1: MSE = 175.8172, R2 = -241.8403\n",
      "Run Ridge_lr_0.001_sto_mom_True_init_zero - Fold 2: MSE = 171.1602, R2 = -237.2524\n",
      "Run Ridge_lr_0.001_sto_mom_True_init_zero - Fold 3: MSE = 178.5682, R2 = -249.2730\n",
      "Run Ridge_lr_0.001_sto_mom_True_init_zero - Fold 4: MSE = 173.9599, R2 = -262.2521\n",
      "Run Ridge_lr_0.001_sto_mom_True_init_zero - Average CV MSE: 175.5362, Average CV R2: -249.5343\n",
      "Completed run: Ridge_lr_0.001_sto_mom_True_init_zero => CV R2: -249.5343\n",
      "🏃 View run Ridge_lr_0.001_sto_mom_True_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/3e95fe80264c475db5bf98bd272ff5d7\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Ridge_lr_0.001_sto_mom_True_init_xavier - Fold 0: MSE = 170.9326, R2 = -246.5640\n",
      "Run Ridge_lr_0.001_sto_mom_True_init_xavier - Fold 1: MSE = 177.8924, R2 = -244.7067\n",
      "Run Ridge_lr_0.001_sto_mom_True_init_xavier - Fold 2: MSE = 173.8547, R2 = -241.0032\n",
      "Run Ridge_lr_0.001_sto_mom_True_init_xavier - Fold 3: MSE = 175.7631, R2 = -245.3414\n",
      "Run Ridge_lr_0.001_sto_mom_True_init_xavier - Fold 4: MSE = 169.6803, R2 = -255.7759\n",
      "Run Ridge_lr_0.001_sto_mom_True_init_xavier - Average CV MSE: 173.6246, Average CV R2: -246.6783\n",
      "Completed run: Ridge_lr_0.001_sto_mom_True_init_xavier => CV R2: -246.6783\n",
      "🏃 View run Ridge_lr_0.001_sto_mom_True_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/11a0cc0271b0422290f145f8395b2b25\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Ridge_lr_0.001_sto_mom_False_init_zero - Fold 0: MSE = 169.6999, R2 = -244.7786\n",
      "Run Ridge_lr_0.001_sto_mom_False_init_zero - Fold 1: MSE = 169.4092, R2 = -232.9895\n",
      "Run Ridge_lr_0.001_sto_mom_False_init_zero - Fold 2: MSE = 168.8360, R2 = -234.0173\n",
      "Run Ridge_lr_0.001_sto_mom_False_init_zero - Fold 3: MSE = 168.8831, R2 = -235.6987\n",
      "Run Ridge_lr_0.001_sto_mom_False_init_zero - Fold 4: MSE = 169.4803, R2 = -255.4731\n",
      "Run Ridge_lr_0.001_sto_mom_False_init_zero - Average CV MSE: 169.2617, Average CV R2: -240.5915\n",
      "Completed run: Ridge_lr_0.001_sto_mom_False_init_zero => CV R2: -240.5915\n",
      "🏃 View run Ridge_lr_0.001_sto_mom_False_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/342a646851c949a09f9ee62fb0a73e9a\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Ridge_lr_0.001_sto_mom_False_init_xavier - Fold 0: MSE = 169.7529, R2 = -244.8555\n",
      "Run Ridge_lr_0.001_sto_mom_False_init_xavier - Fold 1: MSE = 168.6418, R2 = -231.9296\n",
      "Run Ridge_lr_0.001_sto_mom_False_init_xavier - Fold 2: MSE = 169.1418, R2 = -234.4429\n",
      "Run Ridge_lr_0.001_sto_mom_False_init_xavier - Fold 3: MSE = 168.7689, R2 = -235.5387\n",
      "Run Ridge_lr_0.001_sto_mom_False_init_xavier - Fold 4: MSE = 168.9251, R2 = -254.6330\n",
      "Run Ridge_lr_0.001_sto_mom_False_init_xavier - Average CV MSE: 169.0461, Average CV R2: -240.2799\n",
      "Completed run: Ridge_lr_0.001_sto_mom_False_init_xavier => CV R2: -240.2799\n",
      "🏃 View run Ridge_lr_0.001_sto_mom_False_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/2c79f9e79396479e8dbf84c9b02c2573\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Ridge_lr_0.001_mini_mom_True_init_zero - Fold 0: MSE = 169.3575, R2 = -244.2828\n",
      "Run Ridge_lr_0.001_mini_mom_True_init_zero - Fold 1: MSE = 168.5535, R2 = -231.8076\n",
      "Run Ridge_lr_0.001_mini_mom_True_init_zero - Fold 2: MSE = 168.6960, R2 = -233.8224\n",
      "Run Ridge_lr_0.001_mini_mom_True_init_zero - Fold 3: MSE = 168.8328, R2 = -235.6283\n",
      "Run Ridge_lr_0.001_mini_mom_True_init_zero - Fold 4: MSE = 168.9939, R2 = -254.7371\n",
      "Run Ridge_lr_0.001_mini_mom_True_init_zero - Average CV MSE: 168.8867, Average CV R2: -240.0556\n",
      "Completed run: Ridge_lr_0.001_mini_mom_True_init_zero => CV R2: -240.0556\n",
      "🏃 View run Ridge_lr_0.001_mini_mom_True_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/f007fe6ebe8e498dbc89035615627978\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Ridge_lr_0.001_mini_mom_True_init_xavier - Fold 0: MSE = 169.3690, R2 = -244.2994\n",
      "Run Ridge_lr_0.001_mini_mom_True_init_xavier - Fold 1: MSE = 168.5401, R2 = -231.7892\n",
      "Run Ridge_lr_0.001_mini_mom_True_init_xavier - Fold 2: MSE = 168.7582, R2 = -233.9090\n",
      "Run Ridge_lr_0.001_mini_mom_True_init_xavier - Fold 3: MSE = 168.9273, R2 = -235.7607\n",
      "Run Ridge_lr_0.001_mini_mom_True_init_xavier - Fold 4: MSE = 169.1367, R2 = -254.9532\n",
      "Run Ridge_lr_0.001_mini_mom_True_init_xavier - Average CV MSE: 168.9463, Average CV R2: -240.1423\n",
      "Completed run: Ridge_lr_0.001_mini_mom_True_init_xavier => CV R2: -240.1423\n",
      "🏃 View run Ridge_lr_0.001_mini_mom_True_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/9c3afef2a880428190efa2660315476f\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Ridge_lr_0.001_mini_mom_False_init_zero - Fold 0: MSE = 169.3100, R2 = -244.2140\n",
      "Run Ridge_lr_0.001_mini_mom_False_init_zero - Fold 1: MSE = 168.5454, R2 = -231.7964\n",
      "Run Ridge_lr_0.001_mini_mom_False_init_zero - Fold 2: MSE = 168.6470, R2 = -233.7542\n",
      "Run Ridge_lr_0.001_mini_mom_False_init_zero - Fold 3: MSE = 168.8386, R2 = -235.6364\n",
      "Run Ridge_lr_0.001_mini_mom_False_init_zero - Fold 4: MSE = 168.9838, R2 = -254.7219\n",
      "Run Ridge_lr_0.001_mini_mom_False_init_zero - Average CV MSE: 168.8650, Average CV R2: -240.0246\n",
      "Completed run: Ridge_lr_0.001_mini_mom_False_init_zero => CV R2: -240.0246\n",
      "🏃 View run Ridge_lr_0.001_mini_mom_False_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/7440f7f764204dfbaaf8f86b6798e1ab\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Ridge_lr_0.001_mini_mom_False_init_xavier - Fold 0: MSE = 169.2630, R2 = -244.1460\n",
      "Run Ridge_lr_0.001_mini_mom_False_init_xavier - Fold 1: MSE = 168.5241, R2 = -231.7670\n",
      "Run Ridge_lr_0.001_mini_mom_False_init_xavier - Fold 2: MSE = 168.6576, R2 = -233.7688\n",
      "Run Ridge_lr_0.001_mini_mom_False_init_xavier - Fold 3: MSE = 168.9673, R2 = -235.8168\n",
      "Run Ridge_lr_0.001_mini_mom_False_init_xavier - Fold 4: MSE = 169.0031, R2 = -254.7511\n",
      "Run Ridge_lr_0.001_mini_mom_False_init_xavier - Average CV MSE: 168.8830, Average CV R2: -240.0499\n",
      "Completed run: Ridge_lr_0.001_mini_mom_False_init_xavier => CV R2: -240.0499\n",
      "🏃 View run Ridge_lr_0.001_mini_mom_False_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/e2c9cceeb79441509103e2e998cc2b46\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Ridge_lr_0.001_batch_mom_True_init_zero - Fold 0: MSE = 168.8199, R2 = -243.5041\n",
      "Run Ridge_lr_0.001_batch_mom_True_init_zero - Fold 1: MSE = 168.7177, R2 = -232.0345\n",
      "Run Ridge_lr_0.001_batch_mom_True_init_zero - Fold 2: MSE = 168.7284, R2 = -233.8675\n",
      "Run Ridge_lr_0.001_batch_mom_True_init_zero - Fold 3: MSE = 168.8419, R2 = -235.6410\n",
      "Run Ridge_lr_0.001_batch_mom_True_init_zero - Fold 4: MSE = 169.0685, R2 = -254.8501\n",
      "Run Ridge_lr_0.001_batch_mom_True_init_zero - Average CV MSE: 168.8353, Average CV R2: -239.9794\n",
      "Completed run: Ridge_lr_0.001_batch_mom_True_init_zero => CV R2: -239.9794\n",
      "🏃 View run Ridge_lr_0.001_batch_mom_True_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/f914530bc75648dba2e4a5fe115589f6\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Ridge_lr_0.001_batch_mom_True_init_xavier - Fold 0: MSE = 169.2807, R2 = -244.1715\n",
      "Run Ridge_lr_0.001_batch_mom_True_init_xavier - Fold 1: MSE = 168.9024, R2 = -232.2895\n",
      "Run Ridge_lr_0.001_batch_mom_True_init_xavier - Fold 2: MSE = 168.4182, R2 = -233.4356\n",
      "Run Ridge_lr_0.001_batch_mom_True_init_xavier - Fold 3: MSE = 168.9665, R2 = -235.8156\n",
      "Run Ridge_lr_0.001_batch_mom_True_init_xavier - Fold 4: MSE = 168.9897, R2 = -254.7308\n",
      "Run Ridge_lr_0.001_batch_mom_True_init_xavier - Average CV MSE: 168.9115, Average CV R2: -240.0886\n",
      "Completed run: Ridge_lr_0.001_batch_mom_True_init_xavier => CV R2: -240.0886\n",
      "🏃 View run Ridge_lr_0.001_batch_mom_True_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/7070539ae45b4879a13726db6cad4cea\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Ridge_lr_0.001_batch_mom_False_init_zero - Fold 0: MSE = 168.8203, R2 = -243.5047\n",
      "Run Ridge_lr_0.001_batch_mom_False_init_zero - Fold 1: MSE = 169.2385, R2 = -232.7537\n",
      "Run Ridge_lr_0.001_batch_mom_False_init_zero - Fold 2: MSE = 169.2048, R2 = -234.5306\n",
      "Run Ridge_lr_0.001_batch_mom_False_init_zero - Fold 3: MSE = 169.1356, R2 = -236.0527\n",
      "Run Ridge_lr_0.001_batch_mom_False_init_zero - Fold 4: MSE = 169.5586, R2 = -255.5917\n",
      "Run Ridge_lr_0.001_batch_mom_False_init_zero - Average CV MSE: 169.1915, Average CV R2: -240.4867\n",
      "Completed run: Ridge_lr_0.001_batch_mom_False_init_zero => CV R2: -240.4867\n",
      "🏃 View run Ridge_lr_0.001_batch_mom_False_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/8a7071b5253e423895a88f6e16298c32\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Ridge_lr_0.001_batch_mom_False_init_xavier - Fold 0: MSE = 169.0663, R2 = -243.8610\n",
      "Run Ridge_lr_0.001_batch_mom_False_init_xavier - Fold 1: MSE = 170.2843, R2 = -234.1982\n",
      "Run Ridge_lr_0.001_batch_mom_False_init_xavier - Fold 2: MSE = 168.8925, R2 = -234.0959\n",
      "Run Ridge_lr_0.001_batch_mom_False_init_xavier - Fold 3: MSE = 169.8530, R2 = -237.0580\n",
      "Run Ridge_lr_0.001_batch_mom_False_init_xavier - Fold 4: MSE = 169.1198, R2 = -254.9277\n",
      "Run Ridge_lr_0.001_batch_mom_False_init_xavier - Average CV MSE: 169.4432, Average CV R2: -240.8282\n",
      "Completed run: Ridge_lr_0.001_batch_mom_False_init_xavier => CV R2: -240.8282\n",
      "🏃 View run Ridge_lr_0.001_batch_mom_False_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/d7013a1565aa487d8c07fb87503777ff\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Ridge_lr_0.0001_sto_mom_True_init_zero - Fold 0: MSE = 169.1961, R2 = -244.0490\n",
      "Run Ridge_lr_0.0001_sto_mom_True_init_zero - Fold 1: MSE = 168.6239, R2 = -231.9048\n",
      "Run Ridge_lr_0.0001_sto_mom_True_init_zero - Fold 2: MSE = 169.0236, R2 = -234.2784\n",
      "Run Ridge_lr_0.0001_sto_mom_True_init_zero - Fold 3: MSE = 169.0582, R2 = -235.9442\n",
      "Run Ridge_lr_0.0001_sto_mom_True_init_zero - Fold 4: MSE = 169.1880, R2 = -255.0309\n",
      "Run Ridge_lr_0.0001_sto_mom_True_init_zero - Average CV MSE: 169.0180, Average CV R2: -240.2415\n",
      "Completed run: Ridge_lr_0.0001_sto_mom_True_init_zero => CV R2: -240.2415\n",
      "🏃 View run Ridge_lr_0.0001_sto_mom_True_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/caa58988ac794489ac9b2e7c34a7b006\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Ridge_lr_0.0001_sto_mom_True_init_xavier - Fold 0: MSE = 169.3629, R2 = -244.2906\n",
      "Run Ridge_lr_0.0001_sto_mom_True_init_xavier - Fold 1: MSE = 168.7811, R2 = -232.1220\n",
      "Run Ridge_lr_0.0001_sto_mom_True_init_xavier - Fold 2: MSE = 168.7857, R2 = -233.9472\n",
      "Run Ridge_lr_0.0001_sto_mom_True_init_xavier - Fold 3: MSE = 169.3833, R2 = -236.3998\n",
      "Run Ridge_lr_0.0001_sto_mom_True_init_xavier - Fold 4: MSE = 169.7598, R2 = -255.8962\n",
      "Run Ridge_lr_0.0001_sto_mom_True_init_xavier - Average CV MSE: 169.2146, Average CV R2: -240.5312\n",
      "Completed run: Ridge_lr_0.0001_sto_mom_True_init_xavier => CV R2: -240.5312\n",
      "🏃 View run Ridge_lr_0.0001_sto_mom_True_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/c053ab1a3d4348778d680fe799d3fbb8\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Ridge_lr_0.0001_sto_mom_False_init_zero - Fold 0: MSE = 169.3369, R2 = -244.2529\n",
      "Run Ridge_lr_0.0001_sto_mom_False_init_zero - Fold 1: MSE = 168.5238, R2 = -231.7666\n",
      "Run Ridge_lr_0.0001_sto_mom_False_init_zero - Fold 2: MSE = 168.7152, R2 = -233.8491\n",
      "Run Ridge_lr_0.0001_sto_mom_False_init_zero - Fold 3: MSE = 168.9067, R2 = -235.7318\n",
      "Run Ridge_lr_0.0001_sto_mom_False_init_zero - Fold 4: MSE = 169.0209, R2 = -254.7780\n",
      "Run Ridge_lr_0.0001_sto_mom_False_init_zero - Average CV MSE: 168.9007, Average CV R2: -240.0757\n",
      "Completed run: Ridge_lr_0.0001_sto_mom_False_init_zero => CV R2: -240.0757\n",
      "🏃 View run Ridge_lr_0.0001_sto_mom_False_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/ccd65a76f7b24a78b378d2013d598317\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Ridge_lr_0.0001_sto_mom_False_init_xavier - Fold 0: MSE = 169.3779, R2 = -244.3124\n",
      "Run Ridge_lr_0.0001_sto_mom_False_init_xavier - Fold 1: MSE = 168.5153, R2 = -231.7549\n",
      "Run Ridge_lr_0.0001_sto_mom_False_init_xavier - Fold 2: MSE = 168.7171, R2 = -233.8517\n",
      "Run Ridge_lr_0.0001_sto_mom_False_init_xavier - Fold 3: MSE = 168.8567, R2 = -235.6618\n",
      "Run Ridge_lr_0.0001_sto_mom_False_init_xavier - Fold 4: MSE = 168.9782, R2 = -254.7133\n",
      "Run Ridge_lr_0.0001_sto_mom_False_init_xavier - Average CV MSE: 168.8890, Average CV R2: -240.0588\n",
      "Completed run: Ridge_lr_0.0001_sto_mom_False_init_xavier => CV R2: -240.0588\n",
      "🏃 View run Ridge_lr_0.0001_sto_mom_False_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/3b178f32fdc148ee92af3d76d2015d91\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Ridge_lr_0.0001_mini_mom_True_init_zero - Fold 0: MSE = 169.2398, R2 = -244.1122\n",
      "Run Ridge_lr_0.0001_mini_mom_True_init_zero - Fold 1: MSE = 168.5324, R2 = -231.7785\n",
      "Run Ridge_lr_0.0001_mini_mom_True_init_zero - Fold 2: MSE = 168.6544, R2 = -233.7645\n",
      "Run Ridge_lr_0.0001_mini_mom_True_init_zero - Fold 3: MSE = 168.8748, R2 = -235.6871\n",
      "Run Ridge_lr_0.0001_mini_mom_True_init_zero - Fold 4: MSE = 168.9854, R2 = -254.7243\n",
      "Run Ridge_lr_0.0001_mini_mom_True_init_zero - Average CV MSE: 168.8574, Average CV R2: -240.0133\n",
      "Completed run: Ridge_lr_0.0001_mini_mom_True_init_zero => CV R2: -240.0133\n",
      "🏃 View run Ridge_lr_0.0001_mini_mom_True_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/2f0b21342e044575ad6a2caa91a15d7e\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Ridge_lr_0.0001_mini_mom_True_init_xavier - Fold 0: MSE = 169.3916, R2 = -244.3322\n",
      "Run Ridge_lr_0.0001_mini_mom_True_init_xavier - Fold 1: MSE = 168.5673, R2 = -231.8267\n",
      "Run Ridge_lr_0.0001_mini_mom_True_init_xavier - Fold 2: MSE = 168.7037, R2 = -233.8330\n",
      "Run Ridge_lr_0.0001_mini_mom_True_init_xavier - Fold 3: MSE = 169.0412, R2 = -235.9204\n",
      "Run Ridge_lr_0.0001_mini_mom_True_init_xavier - Fold 4: MSE = 169.0524, R2 = -254.8256\n",
      "Run Ridge_lr_0.0001_mini_mom_True_init_xavier - Average CV MSE: 168.9512, Average CV R2: -240.1476\n",
      "Completed run: Ridge_lr_0.0001_mini_mom_True_init_xavier => CV R2: -240.1476\n",
      "🏃 View run Ridge_lr_0.0001_mini_mom_True_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/1d58113310a84a7ca2c680fd86bfc734\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Ridge_lr_0.0001_mini_mom_False_init_zero - Fold 0: MSE = 168.8091, R2 = -243.4885\n",
      "Run Ridge_lr_0.0001_mini_mom_False_init_zero - Fold 1: MSE = 168.7424, R2 = -232.0686\n",
      "Run Ridge_lr_0.0001_mini_mom_False_init_zero - Fold 2: MSE = 168.7557, R2 = -233.9054\n",
      "Run Ridge_lr_0.0001_mini_mom_False_init_zero - Fold 3: MSE = 168.8571, R2 = -235.6623\n",
      "Run Ridge_lr_0.0001_mini_mom_False_init_zero - Fold 4: MSE = 169.0987, R2 = -254.8957\n",
      "Run Ridge_lr_0.0001_mini_mom_False_init_zero - Average CV MSE: 168.8526, Average CV R2: -240.0041\n",
      "Completed run: Ridge_lr_0.0001_mini_mom_False_init_zero => CV R2: -240.0041\n",
      "🏃 View run Ridge_lr_0.0001_mini_mom_False_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/a6f0e79f78974bd4a88f548e25f87bcf\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Ridge_lr_0.0001_mini_mom_False_init_xavier - Fold 0: MSE = 169.2213, R2 = -244.0855\n",
      "Run Ridge_lr_0.0001_mini_mom_False_init_xavier - Fold 1: MSE = 168.7262, R2 = -232.0461\n",
      "Run Ridge_lr_0.0001_mini_mom_False_init_xavier - Fold 2: MSE = 168.7997, R2 = -233.9667\n",
      "Run Ridge_lr_0.0001_mini_mom_False_init_xavier - Fold 3: MSE = 169.0040, R2 = -235.8681\n",
      "Run Ridge_lr_0.0001_mini_mom_False_init_xavier - Fold 4: MSE = 169.1435, R2 = -254.9635\n",
      "Run Ridge_lr_0.0001_mini_mom_False_init_xavier - Average CV MSE: 168.9789, Average CV R2: -240.1860\n",
      "Completed run: Ridge_lr_0.0001_mini_mom_False_init_xavier => CV R2: -240.1860\n",
      "🏃 View run Ridge_lr_0.0001_mini_mom_False_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/b293363160c945eab638fe526c6800d9\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Ridge_lr_0.0001_batch_mom_True_init_zero - Fold 0: MSE = 168.8210, R2 = -243.5058\n",
      "Run Ridge_lr_0.0001_batch_mom_True_init_zero - Fold 1: MSE = 169.3702, R2 = -232.9357\n",
      "Run Ridge_lr_0.0001_batch_mom_True_init_zero - Fold 2: MSE = 169.3304, R2 = -234.7054\n",
      "Run Ridge_lr_0.0001_batch_mom_True_init_zero - Fold 3: MSE = 169.2338, R2 = -236.1902\n",
      "Run Ridge_lr_0.0001_batch_mom_True_init_zero - Fold 4: MSE = 169.6854, R2 = -255.7835\n",
      "Run Ridge_lr_0.0001_batch_mom_True_init_zero - Average CV MSE: 169.2881, Average CV R2: -240.6241\n",
      "Completed run: Ridge_lr_0.0001_batch_mom_True_init_zero => CV R2: -240.6241\n",
      "🏃 View run Ridge_lr_0.0001_batch_mom_True_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/cdffcfc47ef74f3fa1c04c38bfcdb4f5\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Ridge_lr_0.0001_batch_mom_True_init_xavier - Fold 0: MSE = 169.3232, R2 = -244.2332\n",
      "Run Ridge_lr_0.0001_batch_mom_True_init_xavier - Fold 1: MSE = 169.5502, R2 = -233.1843\n",
      "Run Ridge_lr_0.0001_batch_mom_True_init_xavier - Fold 2: MSE = 170.6611, R2 = -236.5577\n",
      "Run Ridge_lr_0.0001_batch_mom_True_init_xavier - Fold 3: MSE = 169.0784, R2 = -235.9724\n",
      "Run Ridge_lr_0.0001_batch_mom_True_init_xavier - Fold 4: MSE = 170.6778, R2 = -257.2854\n",
      "Run Ridge_lr_0.0001_batch_mom_True_init_xavier - Average CV MSE: 169.8581, Average CV R2: -241.4466\n",
      "Completed run: Ridge_lr_0.0001_batch_mom_True_init_xavier => CV R2: -241.4466\n",
      "🏃 View run Ridge_lr_0.0001_batch_mom_True_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/61e83d148f6642358d2baaa4987e0076\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Ridge_lr_0.0001_batch_mom_False_init_zero - Fold 0: MSE = 168.8211, R2 = -243.5059\n",
      "Run Ridge_lr_0.0001_batch_mom_False_init_zero - Fold 1: MSE = 169.3704, R2 = -232.9360\n",
      "Run Ridge_lr_0.0001_batch_mom_False_init_zero - Fold 2: MSE = 169.3306, R2 = -234.7057\n",
      "Run Ridge_lr_0.0001_batch_mom_False_init_zero - Fold 3: MSE = 169.2340, R2 = -236.1905\n",
      "Run Ridge_lr_0.0001_batch_mom_False_init_zero - Fold 4: MSE = 169.6856, R2 = -255.7839\n",
      "Run Ridge_lr_0.0001_batch_mom_False_init_zero - Average CV MSE: 169.2883, Average CV R2: -240.6244\n",
      "Completed run: Ridge_lr_0.0001_batch_mom_False_init_zero => CV R2: -240.6244\n",
      "🏃 View run Ridge_lr_0.0001_batch_mom_False_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/5fdd68b3610345dc854b6b3755c8f1fb\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Ridge_lr_0.0001_batch_mom_False_init_xavier - Fold 0: MSE = 168.8489, R2 = -243.5462\n",
      "Run Ridge_lr_0.0001_batch_mom_False_init_xavier - Fold 1: MSE = 169.5389, R2 = -233.1686\n",
      "Run Ridge_lr_0.0001_batch_mom_False_init_xavier - Fold 2: MSE = 169.5995, R2 = -235.0800\n",
      "Run Ridge_lr_0.0001_batch_mom_False_init_xavier - Fold 3: MSE = 169.6071, R2 = -236.7134\n",
      "Run Ridge_lr_0.0001_batch_mom_False_init_xavier - Fold 4: MSE = 170.5373, R2 = -257.0727\n",
      "Run Ridge_lr_0.0001_batch_mom_False_init_xavier - Average CV MSE: 169.6263, Average CV R2: -241.1162\n",
      "Completed run: Ridge_lr_0.0001_batch_mom_False_init_xavier => CV R2: -241.1162\n",
      "🏃 View run Ridge_lr_0.0001_batch_mom_False_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/380c537d0d1a4c5a8ccb249cda0a3d7e\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Normal_lr_0.01_sto_mom_True_init_zero - Fold 0: MSE = 354.7579, R2 = -512.8008\n",
      "Run Normal_lr_0.01_sto_mom_True_init_zero - Fold 1: MSE = 174.2790, R2 = -239.7158\n",
      "Run Normal_lr_0.01_sto_mom_True_init_zero - Fold 2: MSE = 248.6415, R2 = -345.1053\n",
      "Run Normal_lr_0.01_sto_mom_True_init_zero - Fold 3: MSE = 210.6029, R2 = -294.1712\n",
      "Run Normal_lr_0.01_sto_mom_True_init_zero - Fold 4: MSE = 209.2904, R2 = -315.7175\n",
      "Run Normal_lr_0.01_sto_mom_True_init_zero - Average CV MSE: 239.5143, Average CV R2: -341.5021\n",
      "Completed run: Normal_lr_0.01_sto_mom_True_init_zero => CV R2: -341.5021\n",
      "🏃 View run Normal_lr_0.01_sto_mom_True_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/eea963ee7acb498e918834fd9f1d76ef\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Normal_lr_0.01_sto_mom_True_init_xavier - Fold 0: MSE = 366.3992, R2 = -529.6610\n",
      "Run Normal_lr_0.01_sto_mom_True_init_xavier - Fold 1: MSE = 223.2693, R2 = -307.3817\n",
      "Run Normal_lr_0.01_sto_mom_True_init_xavier - Fold 2: MSE = 500.2559, R2 = -695.3488\n",
      "Run Normal_lr_0.01_sto_mom_True_init_xavier - Fold 3: MSE = 252.4456, R2 = -352.8160\n",
      "Run Normal_lr_0.01_sto_mom_True_init_xavier - Fold 4: MSE = 189.1044, R2 = -285.1702\n",
      "Run Normal_lr_0.01_sto_mom_True_init_xavier - Average CV MSE: 306.2949, Average CV R2: -434.0755\n",
      "Completed run: Normal_lr_0.01_sto_mom_True_init_xavier => CV R2: -434.0755\n",
      "🏃 View run Normal_lr_0.01_sto_mom_True_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/02514e7c57c549128255f20062772c72\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Normal_lr_0.01_sto_mom_False_init_zero - Fold 0: MSE = 175.1771, R2 = -252.7114\n",
      "Run Normal_lr_0.01_sto_mom_False_init_zero - Fold 1: MSE = 174.3226, R2 = -239.7760\n",
      "Run Normal_lr_0.01_sto_mom_False_init_zero - Fold 2: MSE = 173.5089, R2 = -240.5218\n",
      "Run Normal_lr_0.01_sto_mom_False_init_zero - Fold 3: MSE = 171.6971, R2 = -239.6427\n",
      "Run Normal_lr_0.01_sto_mom_False_init_zero - Fold 4: MSE = 170.8505, R2 = -257.5468\n",
      "Run Normal_lr_0.01_sto_mom_False_init_zero - Average CV MSE: 173.1112, Average CV R2: -246.0397\n",
      "Completed run: Normal_lr_0.01_sto_mom_False_init_zero => CV R2: -246.0397\n",
      "🏃 View run Normal_lr_0.01_sto_mom_False_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/b7c24383ba6c4c8289ac37ec86c4c018\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Normal_lr_0.01_sto_mom_False_init_xavier - Fold 0: MSE = 173.2042, R2 = -249.8539\n",
      "Run Normal_lr_0.01_sto_mom_False_init_xavier - Fold 1: MSE = 181.1305, R2 = -249.1791\n",
      "Run Normal_lr_0.01_sto_mom_False_init_xavier - Fold 2: MSE = 173.5434, R2 = -240.5699\n",
      "Run Normal_lr_0.01_sto_mom_False_init_xavier - Fold 3: MSE = 175.6231, R2 = -245.1452\n",
      "Run Normal_lr_0.01_sto_mom_False_init_xavier - Fold 4: MSE = 173.7238, R2 = -261.8948\n",
      "Run Normal_lr_0.01_sto_mom_False_init_xavier - Average CV MSE: 175.4450, Average CV R2: -249.3286\n",
      "Completed run: Normal_lr_0.01_sto_mom_False_init_xavier => CV R2: -249.3286\n",
      "🏃 View run Normal_lr_0.01_sto_mom_False_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/d083ce0998ad4c7ba6710aa157ba4f4d\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Normal_lr_0.01_mini_mom_True_init_zero - Fold 0: MSE = 173.7134, R2 = -250.5915\n",
      "Run Normal_lr_0.01_mini_mom_True_init_zero - Fold 1: MSE = 170.3423, R2 = -234.2784\n",
      "Run Normal_lr_0.01_mini_mom_True_init_zero - Fold 2: MSE = 169.4080, R2 = -234.8135\n",
      "Run Normal_lr_0.01_mini_mom_True_init_zero - Fold 3: MSE = 169.0806, R2 = -235.9755\n",
      "Run Normal_lr_0.01_mini_mom_True_init_zero - Fold 4: MSE = 170.7342, R2 = -257.3707\n",
      "Run Normal_lr_0.01_mini_mom_True_init_zero - Average CV MSE: 170.6557, Average CV R2: -242.6059\n",
      "Completed run: Normal_lr_0.01_mini_mom_True_init_zero => CV R2: -242.6059\n",
      "🏃 View run Normal_lr_0.01_mini_mom_True_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/64f552d90af74341a88eaf71e1b1f18f\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Normal_lr_0.01_mini_mom_True_init_xavier - Fold 0: MSE = 171.3144, R2 = -247.1170\n",
      "Run Normal_lr_0.01_mini_mom_True_init_xavier - Fold 1: MSE = 170.6403, R2 = -234.6899\n",
      "Run Normal_lr_0.01_mini_mom_True_init_xavier - Fold 2: MSE = 169.7891, R2 = -235.3440\n",
      "Run Normal_lr_0.01_mini_mom_True_init_xavier - Fold 3: MSE = 169.3422, R2 = -236.3422\n",
      "Run Normal_lr_0.01_mini_mom_True_init_xavier - Fold 4: MSE = 169.2481, R2 = -255.1218\n",
      "Run Normal_lr_0.01_mini_mom_True_init_xavier - Average CV MSE: 170.0668, Average CV R2: -241.7230\n",
      "Completed run: Normal_lr_0.01_mini_mom_True_init_xavier => CV R2: -241.7230\n",
      "🏃 View run Normal_lr_0.01_mini_mom_True_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/49abdd51af014f318ca8c7677ba45ddf\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Normal_lr_0.01_mini_mom_False_init_zero - Fold 0: MSE = 169.3443, R2 = -244.2637\n",
      "Run Normal_lr_0.01_mini_mom_False_init_zero - Fold 1: MSE = 168.5045, R2 = -231.7400\n",
      "Run Normal_lr_0.01_mini_mom_False_init_zero - Fold 2: MSE = 168.8318, R2 = -234.0113\n",
      "Run Normal_lr_0.01_mini_mom_False_init_zero - Fold 3: MSE = 168.9666, R2 = -235.8158\n",
      "Run Normal_lr_0.01_mini_mom_False_init_zero - Fold 4: MSE = 169.0282, R2 = -254.7890\n",
      "Run Normal_lr_0.01_mini_mom_False_init_zero - Average CV MSE: 168.9351, Average CV R2: -240.1240\n",
      "Completed run: Normal_lr_0.01_mini_mom_False_init_zero => CV R2: -240.1240\n",
      "🏃 View run Normal_lr_0.01_mini_mom_False_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/a7efcbfb869a44fa8cebffb7b7a2ceb3\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Normal_lr_0.01_mini_mom_False_init_xavier - Fold 0: MSE = 169.3477, R2 = -244.2686\n",
      "Run Normal_lr_0.01_mini_mom_False_init_xavier - Fold 1: MSE = 168.4986, R2 = -231.7318\n",
      "Run Normal_lr_0.01_mini_mom_False_init_xavier - Fold 2: MSE = 168.8631, R2 = -234.0550\n",
      "Run Normal_lr_0.01_mini_mom_False_init_xavier - Fold 3: MSE = 169.0230, R2 = -235.8949\n",
      "Run Normal_lr_0.01_mini_mom_False_init_xavier - Fold 4: MSE = 169.2723, R2 = -255.1585\n",
      "Run Normal_lr_0.01_mini_mom_False_init_xavier - Average CV MSE: 169.0009, Average CV R2: -240.2217\n",
      "Completed run: Normal_lr_0.01_mini_mom_False_init_xavier => CV R2: -240.2217\n",
      "🏃 View run Normal_lr_0.01_mini_mom_False_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/a3e7ae13b19540f9984a8baab14cc348\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Normal_lr_0.01_batch_mom_True_init_zero - Fold 0: MSE = 169.9836, R2 = -245.1896\n",
      "Run Normal_lr_0.01_batch_mom_True_init_zero - Fold 1: MSE = 168.4197, R2 = -231.6229\n",
      "Run Normal_lr_0.01_batch_mom_True_init_zero - Fold 2: MSE = 168.5452, R2 = -233.6124\n",
      "Run Normal_lr_0.01_batch_mom_True_init_zero - Fold 3: MSE = 169.0508, R2 = -235.9338\n",
      "Run Normal_lr_0.01_batch_mom_True_init_zero - Fold 4: MSE = 168.8538, R2 = -254.5251\n",
      "Run Normal_lr_0.01_batch_mom_True_init_zero - Average CV MSE: 168.9706, Average CV R2: -240.1768\n",
      "Completed run: Normal_lr_0.01_batch_mom_True_init_zero => CV R2: -240.1768\n",
      "🏃 View run Normal_lr_0.01_batch_mom_True_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/aa354933c3cd43d7b3045995b4ae7edb\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Normal_lr_0.01_batch_mom_True_init_xavier - Fold 0: MSE = 169.2814, R2 = -244.1726\n",
      "Run Normal_lr_0.01_batch_mom_True_init_xavier - Fold 1: MSE = 168.3836, R2 = -231.5730\n",
      "Run Normal_lr_0.01_batch_mom_True_init_xavier - Fold 2: MSE = 168.5388, R2 = -233.6035\n",
      "Run Normal_lr_0.01_batch_mom_True_init_xavier - Fold 3: MSE = 169.0732, R2 = -235.9651\n",
      "Run Normal_lr_0.01_batch_mom_True_init_xavier - Fold 4: MSE = 168.9360, R2 = -254.6495\n",
      "Run Normal_lr_0.01_batch_mom_True_init_xavier - Average CV MSE: 168.8426, Average CV R2: -239.9927\n",
      "Completed run: Normal_lr_0.01_batch_mom_True_init_xavier => CV R2: -239.9927\n",
      "🏃 View run Normal_lr_0.01_batch_mom_True_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/8caf675c58b349afad3139d2b2ab73fb\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Normal_lr_0.01_batch_mom_False_init_zero - Fold 0: MSE = 168.8096, R2 = -243.4893\n",
      "Run Normal_lr_0.01_batch_mom_False_init_zero - Fold 1: MSE = 168.6946, R2 = -232.0026\n",
      "Run Normal_lr_0.01_batch_mom_False_init_zero - Fold 2: MSE = 168.7162, R2 = -233.8505\n",
      "Run Normal_lr_0.01_batch_mom_False_init_zero - Fold 3: MSE = 168.8507, R2 = -235.6534\n",
      "Run Normal_lr_0.01_batch_mom_False_init_zero - Fold 4: MSE = 169.0575, R2 = -254.8333\n",
      "Run Normal_lr_0.01_batch_mom_False_init_zero - Average CV MSE: 168.8257, Average CV R2: -239.9658\n",
      "Completed run: Normal_lr_0.01_batch_mom_False_init_zero => CV R2: -239.9658\n",
      "🏃 View run Normal_lr_0.01_batch_mom_False_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/494e7a2142ab4d3e8e9c2dd9cdcb0878\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Normal_lr_0.01_batch_mom_False_init_xavier - Fold 0: MSE = 168.8704, R2 = -243.5773\n",
      "Run Normal_lr_0.01_batch_mom_False_init_xavier - Fold 1: MSE = 168.9822, R2 = -232.3998\n",
      "Run Normal_lr_0.01_batch_mom_False_init_xavier - Fold 2: MSE = 168.7073, R2 = -233.8381\n",
      "Run Normal_lr_0.01_batch_mom_False_init_xavier - Fold 3: MSE = 169.2560, R2 = -236.2213\n",
      "Run Normal_lr_0.01_batch_mom_False_init_xavier - Fold 4: MSE = 169.1637, R2 = -254.9941\n",
      "Run Normal_lr_0.01_batch_mom_False_init_xavier - Average CV MSE: 168.9959, Average CV R2: -240.2061\n",
      "Completed run: Normal_lr_0.01_batch_mom_False_init_xavier => CV R2: -240.2061\n",
      "🏃 View run Normal_lr_0.01_batch_mom_False_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/a16dc371a125442bb1a1228088b41e97\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Normal_lr_0.001_sto_mom_True_init_zero - Fold 0: MSE = 171.3217, R2 = -247.1276\n",
      "Run Normal_lr_0.001_sto_mom_True_init_zero - Fold 1: MSE = 178.5284, R2 = -245.5851\n",
      "Run Normal_lr_0.001_sto_mom_True_init_zero - Fold 2: MSE = 170.5604, R2 = -236.4175\n",
      "Run Normal_lr_0.001_sto_mom_True_init_zero - Fold 3: MSE = 172.5494, R2 = -240.8372\n",
      "Run Normal_lr_0.001_sto_mom_True_init_zero - Fold 4: MSE = 169.0764, R2 = -254.8619\n",
      "Run Normal_lr_0.001_sto_mom_True_init_zero - Average CV MSE: 172.4073, Average CV R2: -244.9659\n",
      "Completed run: Normal_lr_0.001_sto_mom_True_init_zero => CV R2: -244.9659\n",
      "🏃 View run Normal_lr_0.001_sto_mom_True_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/2193893214df41c281219080ef9b42ef\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Normal_lr_0.001_sto_mom_True_init_xavier - Fold 0: MSE = 184.9034, R2 = -266.7982\n",
      "Run Normal_lr_0.001_sto_mom_True_init_xavier - Fold 1: MSE = 172.3356, R2 = -237.0316\n",
      "Run Normal_lr_0.001_sto_mom_True_init_xavier - Fold 2: MSE = 170.8358, R2 = -236.8009\n",
      "Run Normal_lr_0.001_sto_mom_True_init_xavier - Fold 3: MSE = 170.0828, R2 = -237.3801\n",
      "Run Normal_lr_0.001_sto_mom_True_init_xavier - Fold 4: MSE = 170.2058, R2 = -256.5711\n",
      "Run Normal_lr_0.001_sto_mom_True_init_xavier - Average CV MSE: 173.6727, Average CV R2: -246.9164\n",
      "Completed run: Normal_lr_0.001_sto_mom_True_init_xavier => CV R2: -246.9164\n",
      "🏃 View run Normal_lr_0.001_sto_mom_True_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/8e88a4fb2caf43289481d14338471cec\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Normal_lr_0.001_sto_mom_False_init_zero - Fold 0: MSE = 170.9849, R2 = -246.6397\n",
      "Run Normal_lr_0.001_sto_mom_False_init_zero - Fold 1: MSE = 168.3860, R2 = -231.5763\n",
      "Run Normal_lr_0.001_sto_mom_False_init_zero - Fold 2: MSE = 169.1753, R2 = -234.4895\n",
      "Run Normal_lr_0.001_sto_mom_False_init_zero - Fold 3: MSE = 168.9521, R2 = -235.7955\n",
      "Run Normal_lr_0.001_sto_mom_False_init_zero - Fold 4: MSE = 169.4397, R2 = -255.4117\n",
      "Run Normal_lr_0.001_sto_mom_False_init_zero - Average CV MSE: 169.3876, Average CV R2: -240.7826\n",
      "Completed run: Normal_lr_0.001_sto_mom_False_init_zero => CV R2: -240.7826\n",
      "🏃 View run Normal_lr_0.001_sto_mom_False_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/d7e612add47b4980a370a6700b9cf675\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Normal_lr_0.001_sto_mom_False_init_xavier - Fold 0: MSE = 168.8078, R2 = -243.4866\n",
      "Run Normal_lr_0.001_sto_mom_False_init_xavier - Fold 1: MSE = 168.7751, R2 = -232.1137\n",
      "Run Normal_lr_0.001_sto_mom_False_init_xavier - Fold 2: MSE = 168.9356, R2 = -234.1559\n",
      "Run Normal_lr_0.001_sto_mom_False_init_xavier - Fold 3: MSE = 168.9774, R2 = -235.8308\n",
      "Run Normal_lr_0.001_sto_mom_False_init_xavier - Fold 4: MSE = 169.0857, R2 = -254.8760\n",
      "Run Normal_lr_0.001_sto_mom_False_init_xavier - Average CV MSE: 168.9163, Average CV R2: -240.0926\n",
      "Completed run: Normal_lr_0.001_sto_mom_False_init_xavier => CV R2: -240.0926\n",
      "🏃 View run Normal_lr_0.001_sto_mom_False_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/56842c61cba8427d828c0a082d7277bd\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Normal_lr_0.001_mini_mom_True_init_zero - Fold 0: MSE = 169.4408, R2 = -244.4035\n",
      "Run Normal_lr_0.001_mini_mom_True_init_zero - Fold 1: MSE = 168.5513, R2 = -231.8046\n",
      "Run Normal_lr_0.001_mini_mom_True_init_zero - Fold 2: MSE = 168.8686, R2 = -234.0626\n",
      "Run Normal_lr_0.001_mini_mom_True_init_zero - Fold 3: MSE = 168.9904, R2 = -235.8491\n",
      "Run Normal_lr_0.001_mini_mom_True_init_zero - Fold 4: MSE = 169.0892, R2 = -254.8814\n",
      "Run Normal_lr_0.001_mini_mom_True_init_zero - Average CV MSE: 168.9881, Average CV R2: -240.2003\n",
      "Completed run: Normal_lr_0.001_mini_mom_True_init_zero => CV R2: -240.2003\n",
      "🏃 View run Normal_lr_0.001_mini_mom_True_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/7b5fdb1f463a4d9eba4412eea012deaa\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Normal_lr_0.001_mini_mom_True_init_xavier - Fold 0: MSE = 169.4283, R2 = -244.3854\n",
      "Run Normal_lr_0.001_mini_mom_True_init_xavier - Fold 1: MSE = 168.5467, R2 = -231.7983\n",
      "Run Normal_lr_0.001_mini_mom_True_init_xavier - Fold 2: MSE = 168.8574, R2 = -234.0470\n",
      "Run Normal_lr_0.001_mini_mom_True_init_xavier - Fold 3: MSE = 168.9285, R2 = -235.7624\n",
      "Run Normal_lr_0.001_mini_mom_True_init_xavier - Fold 4: MSE = 169.1161, R2 = -254.9221\n",
      "Run Normal_lr_0.001_mini_mom_True_init_xavier - Average CV MSE: 168.9754, Average CV R2: -240.1830\n",
      "Completed run: Normal_lr_0.001_mini_mom_True_init_xavier => CV R2: -240.1830\n",
      "🏃 View run Normal_lr_0.001_mini_mom_True_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/be1cf73e00bc4d8b8d3c5b84bbd055a1\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Normal_lr_0.001_mini_mom_False_init_zero - Fold 0: MSE = 169.4384, R2 = -244.4000\n",
      "Run Normal_lr_0.001_mini_mom_False_init_zero - Fold 1: MSE = 168.4987, R2 = -231.7320\n",
      "Run Normal_lr_0.001_mini_mom_False_init_zero - Fold 2: MSE = 168.6330, R2 = -233.7347\n",
      "Run Normal_lr_0.001_mini_mom_False_init_zero - Fold 3: MSE = 168.8453, R2 = -235.6458\n",
      "Run Normal_lr_0.001_mini_mom_False_init_zero - Fold 4: MSE = 168.9606, R2 = -254.6867\n",
      "Run Normal_lr_0.001_mini_mom_False_init_zero - Average CV MSE: 168.8752, Average CV R2: -240.0398\n",
      "Completed run: Normal_lr_0.001_mini_mom_False_init_zero => CV R2: -240.0398\n",
      "🏃 View run Normal_lr_0.001_mini_mom_False_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/13ff041671664ee4bfee33138026cc56\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Normal_lr_0.001_mini_mom_False_init_xavier - Fold 0: MSE = 169.4963, R2 = -244.4838\n",
      "Run Normal_lr_0.001_mini_mom_False_init_xavier - Fold 1: MSE = 168.5233, R2 = -231.7659\n",
      "Run Normal_lr_0.001_mini_mom_False_init_xavier - Fold 2: MSE = 168.5413, R2 = -233.6071\n",
      "Run Normal_lr_0.001_mini_mom_False_init_xavier - Fold 3: MSE = 168.9066, R2 = -235.7317\n",
      "Run Normal_lr_0.001_mini_mom_False_init_xavier - Fold 4: MSE = 168.9512, R2 = -254.6725\n",
      "Run Normal_lr_0.001_mini_mom_False_init_xavier - Average CV MSE: 168.8838, Average CV R2: -240.0522\n",
      "Completed run: Normal_lr_0.001_mini_mom_False_init_xavier => CV R2: -240.0522\n",
      "🏃 View run Normal_lr_0.001_mini_mom_False_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/8fbd7045f3c744a9b606d19da7e8978e\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Normal_lr_0.001_batch_mom_True_init_zero - Fold 0: MSE = 168.8199, R2 = -243.5041\n",
      "Run Normal_lr_0.001_batch_mom_True_init_zero - Fold 1: MSE = 168.7049, R2 = -232.0168\n",
      "Run Normal_lr_0.001_batch_mom_True_init_zero - Fold 2: MSE = 168.7171, R2 = -233.8518\n",
      "Run Normal_lr_0.001_batch_mom_True_init_zero - Fold 3: MSE = 168.8380, R2 = -235.6355\n",
      "Run Normal_lr_0.001_batch_mom_True_init_zero - Fold 4: MSE = 169.0564, R2 = -254.8317\n",
      "Run Normal_lr_0.001_batch_mom_True_init_zero - Average CV MSE: 168.8273, Average CV R2: -239.9680\n",
      "Completed run: Normal_lr_0.001_batch_mom_True_init_zero => CV R2: -239.9680\n",
      "🏃 View run Normal_lr_0.001_batch_mom_True_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/70aac6f9408142018514f48bda787fce\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Normal_lr_0.001_batch_mom_True_init_xavier - Fold 0: MSE = 169.3194, R2 = -244.2277\n",
      "Run Normal_lr_0.001_batch_mom_True_init_xavier - Fold 1: MSE = 168.7224, R2 = -232.0410\n",
      "Run Normal_lr_0.001_batch_mom_True_init_xavier - Fold 2: MSE = 169.0482, R2 = -234.3127\n",
      "Run Normal_lr_0.001_batch_mom_True_init_xavier - Fold 3: MSE = 169.0780, R2 = -235.9719\n",
      "Run Normal_lr_0.001_batch_mom_True_init_xavier - Fold 4: MSE = 169.1985, R2 = -255.0467\n",
      "Run Normal_lr_0.001_batch_mom_True_init_xavier - Average CV MSE: 169.0733, Average CV R2: -240.3200\n",
      "Completed run: Normal_lr_0.001_batch_mom_True_init_xavier => CV R2: -240.3200\n",
      "🏃 View run Normal_lr_0.001_batch_mom_True_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/f33b9df5221c42aaa38fce4c4ed8e38b\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Normal_lr_0.001_batch_mom_False_init_zero - Fold 0: MSE = 168.8203, R2 = -243.5047\n",
      "Run Normal_lr_0.001_batch_mom_False_init_zero - Fold 1: MSE = 169.2378, R2 = -232.7529\n",
      "Run Normal_lr_0.001_batch_mom_False_init_zero - Fold 2: MSE = 169.2042, R2 = -234.5298\n",
      "Run Normal_lr_0.001_batch_mom_False_init_zero - Fold 3: MSE = 169.1352, R2 = -236.0520\n",
      "Run Normal_lr_0.001_batch_mom_False_init_zero - Fold 4: MSE = 169.5580, R2 = -255.5908\n",
      "Run Normal_lr_0.001_batch_mom_False_init_zero - Average CV MSE: 169.1911, Average CV R2: -240.4860\n",
      "Completed run: Normal_lr_0.001_batch_mom_False_init_zero => CV R2: -240.4860\n",
      "🏃 View run Normal_lr_0.001_batch_mom_False_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/bb9df7d24a2241ffac5979d79249bf05\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Normal_lr_0.001_batch_mom_False_init_xavier - Fold 0: MSE = 169.1232, R2 = -243.9435\n",
      "Run Normal_lr_0.001_batch_mom_False_init_xavier - Fold 1: MSE = 168.9487, R2 = -232.3535\n",
      "Run Normal_lr_0.001_batch_mom_False_init_xavier - Fold 2: MSE = 169.3876, R2 = -234.7851\n",
      "Run Normal_lr_0.001_batch_mom_False_init_xavier - Fold 3: MSE = 168.8539, R2 = -235.6578\n",
      "Run Normal_lr_0.001_batch_mom_False_init_xavier - Fold 4: MSE = 169.0283, R2 = -254.7892\n",
      "Run Normal_lr_0.001_batch_mom_False_init_xavier - Average CV MSE: 169.0683, Average CV R2: -240.3058\n",
      "Completed run: Normal_lr_0.001_batch_mom_False_init_xavier => CV R2: -240.3058\n",
      "🏃 View run Normal_lr_0.001_batch_mom_False_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/525e3895c32b47b88b9d5fdb01729a2e\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Normal_lr_0.0001_sto_mom_True_init_zero - Fold 0: MSE = 169.8517, R2 = -244.9986\n",
      "Run Normal_lr_0.0001_sto_mom_True_init_zero - Fold 1: MSE = 168.8736, R2 = -232.2498\n",
      "Run Normal_lr_0.0001_sto_mom_True_init_zero - Fold 2: MSE = 169.1189, R2 = -234.4110\n",
      "Run Normal_lr_0.0001_sto_mom_True_init_zero - Fold 3: MSE = 169.3728, R2 = -236.3851\n",
      "Run Normal_lr_0.0001_sto_mom_True_init_zero - Fold 4: MSE = 169.7672, R2 = -255.9074\n",
      "Run Normal_lr_0.0001_sto_mom_True_init_zero - Average CV MSE: 169.3969, Average CV R2: -240.7904\n",
      "Completed run: Normal_lr_0.0001_sto_mom_True_init_zero => CV R2: -240.7904\n",
      "🏃 View run Normal_lr_0.0001_sto_mom_True_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/56c789e327ca434e932d0086eb7ca535\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Normal_lr_0.0001_sto_mom_True_init_xavier - Fold 0: MSE = 170.0317, R2 = -245.2593\n",
      "Run Normal_lr_0.0001_sto_mom_True_init_xavier - Fold 1: MSE = 168.6865, R2 = -231.9913\n",
      "Run Normal_lr_0.0001_sto_mom_True_init_xavier - Fold 2: MSE = 169.0395, R2 = -234.3005\n",
      "Run Normal_lr_0.0001_sto_mom_True_init_xavier - Fold 3: MSE = 169.4771, R2 = -236.5313\n",
      "Run Normal_lr_0.0001_sto_mom_True_init_xavier - Fold 4: MSE = 169.6867, R2 = -255.7855\n",
      "Run Normal_lr_0.0001_sto_mom_True_init_xavier - Average CV MSE: 169.3843, Average CV R2: -240.7736\n",
      "Completed run: Normal_lr_0.0001_sto_mom_True_init_xavier => CV R2: -240.7736\n",
      "🏃 View run Normal_lr_0.0001_sto_mom_True_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/f2feaf9ca03b4e82ad259badd8fe6fac\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Normal_lr_0.0001_sto_mom_False_init_zero - Fold 0: MSE = 169.4542, R2 = -244.4228\n",
      "Run Normal_lr_0.0001_sto_mom_False_init_zero - Fold 1: MSE = 168.5099, R2 = -231.7474\n",
      "Run Normal_lr_0.0001_sto_mom_False_init_zero - Fold 2: MSE = 168.8158, R2 = -233.9891\n",
      "Run Normal_lr_0.0001_sto_mom_False_init_zero - Fold 3: MSE = 168.9896, R2 = -235.8480\n",
      "Run Normal_lr_0.0001_sto_mom_False_init_zero - Fold 4: MSE = 168.9896, R2 = -254.7306\n",
      "Run Normal_lr_0.0001_sto_mom_False_init_zero - Average CV MSE: 168.9518, Average CV R2: -240.1476\n",
      "Completed run: Normal_lr_0.0001_sto_mom_False_init_zero => CV R2: -240.1476\n",
      "🏃 View run Normal_lr_0.0001_sto_mom_False_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/e277894425654a7cb8810f4a2b02682b\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Normal_lr_0.0001_sto_mom_False_init_xavier - Fold 0: MSE = 169.4395, R2 = -244.4015\n",
      "Run Normal_lr_0.0001_sto_mom_False_init_xavier - Fold 1: MSE = 168.4618, R2 = -231.6810\n",
      "Run Normal_lr_0.0001_sto_mom_False_init_xavier - Fold 2: MSE = 168.8479, R2 = -234.0337\n",
      "Run Normal_lr_0.0001_sto_mom_False_init_xavier - Fold 3: MSE = 168.9788, R2 = -235.8329\n",
      "Run Normal_lr_0.0001_sto_mom_False_init_xavier - Fold 4: MSE = 169.0963, R2 = -254.8922\n",
      "Run Normal_lr_0.0001_sto_mom_False_init_xavier - Average CV MSE: 168.9649, Average CV R2: -240.1683\n",
      "Completed run: Normal_lr_0.0001_sto_mom_False_init_xavier => CV R2: -240.1683\n",
      "🏃 View run Normal_lr_0.0001_sto_mom_False_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/74e5651200304628b74f78ada2fd8a86\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Normal_lr_0.0001_mini_mom_True_init_zero - Fold 0: MSE = 169.4405, R2 = -244.4031\n",
      "Run Normal_lr_0.0001_mini_mom_True_init_zero - Fold 1: MSE = 168.5129, R2 = -231.7516\n",
      "Run Normal_lr_0.0001_mini_mom_True_init_zero - Fold 2: MSE = 168.6322, R2 = -233.7336\n",
      "Run Normal_lr_0.0001_mini_mom_True_init_zero - Fold 3: MSE = 168.8759, R2 = -235.6887\n",
      "Run Normal_lr_0.0001_mini_mom_True_init_zero - Fold 4: MSE = 168.9661, R2 = -254.6951\n",
      "Run Normal_lr_0.0001_mini_mom_True_init_zero - Average CV MSE: 168.8855, Average CV R2: -240.0544\n",
      "Completed run: Normal_lr_0.0001_mini_mom_True_init_zero => CV R2: -240.0544\n",
      "🏃 View run Normal_lr_0.0001_mini_mom_True_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/5a7f04c8e9b9468f9229f36a27d69d38\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Normal_lr_0.0001_mini_mom_True_init_xavier - Fold 0: MSE = 169.4984, R2 = -244.4868\n",
      "Run Normal_lr_0.0001_mini_mom_True_init_xavier - Fold 1: MSE = 168.5190, R2 = -231.7600\n",
      "Run Normal_lr_0.0001_mini_mom_True_init_xavier - Fold 2: MSE = 168.6868, R2 = -233.8095\n",
      "Run Normal_lr_0.0001_mini_mom_True_init_xavier - Fold 3: MSE = 168.6971, R2 = -235.4380\n",
      "Run Normal_lr_0.0001_mini_mom_True_init_xavier - Fold 4: MSE = 169.0070, R2 = -254.7570\n",
      "Run Normal_lr_0.0001_mini_mom_True_init_xavier - Average CV MSE: 168.8817, Average CV R2: -240.0503\n",
      "Completed run: Normal_lr_0.0001_mini_mom_True_init_xavier => CV R2: -240.0503\n",
      "🏃 View run Normal_lr_0.0001_mini_mom_True_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/720fd01c032946f7bd80cd457006c073\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Normal_lr_0.0001_mini_mom_False_init_zero - Fold 0: MSE = 168.8090, R2 = -243.4885\n",
      "Run Normal_lr_0.0001_mini_mom_False_init_zero - Fold 1: MSE = 168.7251, R2 = -232.0447\n",
      "Run Normal_lr_0.0001_mini_mom_False_init_zero - Fold 2: MSE = 168.7409, R2 = -233.8849\n",
      "Run Normal_lr_0.0001_mini_mom_False_init_zero - Fold 3: MSE = 168.8535, R2 = -235.6573\n",
      "Run Normal_lr_0.0001_mini_mom_False_init_zero - Fold 4: MSE = 169.0834, R2 = -254.8726\n",
      "Run Normal_lr_0.0001_mini_mom_False_init_zero - Average CV MSE: 168.8424, Average CV R2: -239.9896\n",
      "Completed run: Normal_lr_0.0001_mini_mom_False_init_zero => CV R2: -239.9896\n",
      "🏃 View run Normal_lr_0.0001_mini_mom_False_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/1c9c5bdae37b4da790cbc48c71268468\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Normal_lr_0.0001_mini_mom_False_init_xavier - Fold 0: MSE = 168.6432, R2 = -243.2483\n",
      "Run Normal_lr_0.0001_mini_mom_False_init_xavier - Fold 1: MSE = 169.2135, R2 = -232.7193\n",
      "Run Normal_lr_0.0001_mini_mom_False_init_xavier - Fold 2: MSE = 169.0025, R2 = -234.2489\n",
      "Run Normal_lr_0.0001_mini_mom_False_init_xavier - Fold 3: MSE = 168.6254, R2 = -235.3376\n",
      "Run Normal_lr_0.0001_mini_mom_False_init_xavier - Fold 4: MSE = 169.3313, R2 = -255.2477\n",
      "Run Normal_lr_0.0001_mini_mom_False_init_xavier - Average CV MSE: 168.9632, Average CV R2: -240.1604\n",
      "Completed run: Normal_lr_0.0001_mini_mom_False_init_xavier => CV R2: -240.1604\n",
      "🏃 View run Normal_lr_0.0001_mini_mom_False_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/02623e6be603424e82ee87341b935fec\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Normal_lr_0.0001_batch_mom_True_init_zero - Fold 0: MSE = 168.8210, R2 = -243.5058\n",
      "Run Normal_lr_0.0001_batch_mom_True_init_zero - Fold 1: MSE = 169.3702, R2 = -232.9357\n",
      "Run Normal_lr_0.0001_batch_mom_True_init_zero - Fold 2: MSE = 169.3304, R2 = -234.7054\n",
      "Run Normal_lr_0.0001_batch_mom_True_init_zero - Fold 3: MSE = 169.2338, R2 = -236.1902\n",
      "Run Normal_lr_0.0001_batch_mom_True_init_zero - Fold 4: MSE = 169.6854, R2 = -255.7835\n",
      "Run Normal_lr_0.0001_batch_mom_True_init_zero - Average CV MSE: 169.2881, Average CV R2: -240.6241\n",
      "Completed run: Normal_lr_0.0001_batch_mom_True_init_zero => CV R2: -240.6241\n",
      "🏃 View run Normal_lr_0.0001_batch_mom_True_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/dd5c13b715b34015b7fa1e28313be4ca\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Normal_lr_0.0001_batch_mom_True_init_xavier - Fold 0: MSE = 168.8839, R2 = -243.5969\n",
      "Run Normal_lr_0.0001_batch_mom_True_init_xavier - Fold 1: MSE = 168.8587, R2 = -232.2293\n",
      "Run Normal_lr_0.0001_batch_mom_True_init_xavier - Fold 2: MSE = 169.4871, R2 = -234.9236\n",
      "Run Normal_lr_0.0001_batch_mom_True_init_xavier - Fold 3: MSE = 169.3673, R2 = -236.3773\n",
      "Run Normal_lr_0.0001_batch_mom_True_init_xavier - Fold 4: MSE = 170.5625, R2 = -257.1109\n",
      "Run Normal_lr_0.0001_batch_mom_True_init_xavier - Average CV MSE: 169.4319, Average CV R2: -240.8476\n",
      "Completed run: Normal_lr_0.0001_batch_mom_True_init_xavier => CV R2: -240.8476\n",
      "🏃 View run Normal_lr_0.0001_batch_mom_True_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/a7b4ced4358c4b63b841885186d0d5b3\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Normal_lr_0.0001_batch_mom_False_init_zero - Fold 0: MSE = 168.8211, R2 = -243.5059\n",
      "Run Normal_lr_0.0001_batch_mom_False_init_zero - Fold 1: MSE = 169.3704, R2 = -232.9360\n",
      "Run Normal_lr_0.0001_batch_mom_False_init_zero - Fold 2: MSE = 169.3306, R2 = -234.7057\n",
      "Run Normal_lr_0.0001_batch_mom_False_init_zero - Fold 3: MSE = 169.2340, R2 = -236.1905\n",
      "Run Normal_lr_0.0001_batch_mom_False_init_zero - Fold 4: MSE = 169.6856, R2 = -255.7839\n",
      "Run Normal_lr_0.0001_batch_mom_False_init_zero - Average CV MSE: 169.2883, Average CV R2: -240.6244\n",
      "Completed run: Normal_lr_0.0001_batch_mom_False_init_zero => CV R2: -240.6244\n",
      "🏃 View run Normal_lr_0.0001_batch_mom_False_init_zero at: http://localhost:5001/#/experiments/952159732461498036/runs/da1d6c9a3cfc4d17a62eac1b45eba65b\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Run Normal_lr_0.0001_batch_mom_False_init_xavier - Fold 0: MSE = 169.4128, R2 = -244.3629\n",
      "Run Normal_lr_0.0001_batch_mom_False_init_xavier - Fold 1: MSE = 170.3898, R2 = -234.3440\n",
      "Run Normal_lr_0.0001_batch_mom_False_init_xavier - Fold 2: MSE = 170.4687, R2 = -236.2900\n",
      "Run Normal_lr_0.0001_batch_mom_False_init_xavier - Fold 3: MSE = 168.5905, R2 = -235.2886\n",
      "Run Normal_lr_0.0001_batch_mom_False_init_xavier - Fold 4: MSE = 169.6184, R2 = -255.6821\n",
      "Run Normal_lr_0.0001_batch_mom_False_init_xavier - Average CV MSE: 169.6960, Average CV R2: -241.1935\n",
      "Completed run: Normal_lr_0.0001_batch_mom_False_init_xavier => CV R2: -241.1935\n",
      "🏃 View run Normal_lr_0.0001_batch_mom_False_init_xavier at: http://localhost:5001/#/experiments/952159732461498036/runs/2a5ecfab1edd44f78dec04740a99f7f3\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n",
      "Final Results:\n",
      "    Regularization  Learning_Rate GD_Method  Use_Momentum Initialization  \\\n",
      "0       Polynomial          0.010      mini         False           zero   \n",
      "1       Polynomial          0.001       sto         False           zero   \n",
      "2       Polynomial          0.001      mini          True         xavier   \n",
      "3       Polynomial          0.010      mini         False         xavier   \n",
      "4       Polynomial          0.001      mini          True           zero   \n",
      "..             ...            ...       ...           ...            ...   \n",
      "139     Polynomial          0.001       sto          True         xavier   \n",
      "140     Polynomial          0.001       sto          True           zero   \n",
      "141     Polynomial          0.010       sto         False         xavier   \n",
      "142     Polynomial          0.010       sto         False           zero   \n",
      "143     Polynomial          0.010       sto          True           zero   \n",
      "\n",
      "     Degree    CV_MSE     CV_R2  \n",
      "0       2.0  0.086570  0.876535  \n",
      "1       2.0  0.086745  0.876331  \n",
      "2       2.0  0.086734  0.876331  \n",
      "3       2.0  0.087108  0.875788  \n",
      "4       2.0  0.087650  0.875035  \n",
      "..      ...       ...       ...  \n",
      "139     2.0       inf      -inf  \n",
      "140     2.0       inf      -inf  \n",
      "141     2.0       inf      -inf  \n",
      "142     2.0       inf      -inf  \n",
      "143     2.0       inf      -inf  \n",
      "\n",
      "[144 rows x 8 columns]\n"
     ]
    }
   ],
   "source": [
    "import numpy as np\n",
    "import pandas as pd\n",
    "import mlflow\n",
    "from sklearn.model_selection import KFold\n",
    "from sklearn.preprocessing import PolynomialFeatures\n",
    "\n",
    "# --- Hyperparameter Grid ---\n",
    "regularization_options = {\n",
    "    \"Polynomial\": {\"degree\": 2},  \n",
    "    \"Lasso\": LassoPenalty(0.1),\n",
    "    \"Ridge\": RidgePenalty(0.1),\n",
    "    \"Normal\": None  # No regularization\n",
    "}\n",
    "momentum_options = [True, False]\n",
    "gd_methods = ['sto', 'mini', 'batch']\n",
    "init_methods = ['zero', 'xavier']\n",
    "learning_rates = [0.01, 0.001, 0.0001]\n",
    "\n",
    "# --- Setup MLflow ---\n",
    "mlflow.set_tracking_uri(\"http://localhost:5001\")\n",
    "mlflow.set_experiment(\"Car Price Prediction Experiment\")\n",
    "\n",
    "\n",
    "kf = KFold(n_splits=5, shuffle=True, random_state=42)\n",
    "\n",
    "# --- Initialize Tracking Variables ---\n",
    "results = []\n",
    "best_model = None\n",
    "best_cv_r2 = -np.inf\n",
    "best_config = None\n",
    "best_poly = None \n",
    "\n",
    "# --- Grid Search ---\n",
    "for reg_name, reg_val in regularization_options.items():\n",
    "    for lr in learning_rates:\n",
    "        for method in gd_methods:\n",
    "            for use_mom in momentum_options:\n",
    "                for init_method in init_methods:\n",
    "                    run_name = f\"{reg_name}_lr_{lr}_{method}_mom_{use_mom}_init_{init_method}\"\n",
    "                    with mlflow.start_run(run_name=run_name):\n",
    "                        # If using Polynomial features, transform the training data.\n",
    "                        if reg_name == \"Polynomial\":\n",
    "                            degree = regularization_options[reg_name][\"degree\"]\n",
    "                            poly = PolynomialFeatures(degree=degree)\n",
    "                            X_train_trans = poly.fit_transform(X_train_scaled)\n",
    "                            mlflow.log_param(\"Degree\", degree)\n",
    "                        else:\n",
    "                            X_train_trans = X_train_scaled\n",
    "                        \n",
    "                        # Log hyperparameters.\n",
    "                        mlflow.log_param(\"Regularization\", reg_name)\n",
    "                        mlflow.log_param(\"Learning_Rate\", lr)\n",
    "                        mlflow.log_param(\"GD_Method\", method)\n",
    "                        mlflow.log_param(\"Use_Momentum\", use_mom)\n",
    "                        mlflow.log_param(\"Initialization\", init_method)\n",
    "                        \n",
    "                        # For Polynomial, no regularization penalty.\n",
    "                        reg_obj = reg_val if reg_name != \"Polynomial\" else None\n",
    "                        \n",
    "                        # Instantiate LinearRegression model with the current hyperparameters.\n",
    "                        model = LinearRegression(\n",
    "                            regularization=reg_obj,\n",
    "                            lr=lr,\n",
    "                            method=method,\n",
    "                            num_epochs=50,\n",
    "                            batch_size=50,\n",
    "                            cv=kf,\n",
    "                            init_method=init_method,\n",
    "                            use_momentum=use_mom,\n",
    "                            momentum=0.9\n",
    "                        )\n",
    "                        \n",
    "                        # Fit the model on the training data.\n",
    "                        model.fit(X_train_trans, y_train)\n",
    "                        \n",
    "                        # Loop over each fold and log its metrics.\n",
    "                        for fold_index, fold_score in enumerate(model.kfold_scores):\n",
    "                            print(f\"Run {run_name} - Fold {fold_index}: MSE = {fold_score['mse']:.4f}, R2 = {fold_score['r2']:.4f}\")\n",
    "                            mlflow.log_metric(f\"Fold_{fold_index}_MSE\", fold_score['mse'])\n",
    "                            mlflow.log_metric(f\"Fold_{fold_index}_R2\", fold_score['r2'])\n",
    "                        \n",
    "                        # Compute average CV metrics.\n",
    "                        avg_mse = np.mean([fold[\"mse\"] for fold in model.kfold_scores])\n",
    "                        avg_r2  = np.mean([fold[\"r2\"] for fold in model.kfold_scores])\n",
    "                        mlflow.log_metric(\"CV_MSE\", avg_mse)\n",
    "                        mlflow.log_metric(\"CV_R2\", avg_r2)\n",
    "                        \n",
    "                        # Print final average CV metrics.\n",
    "                        print(f\"Run {run_name} - Average CV MSE: {avg_mse:.4f}, Average CV R2: {avg_r2:.4f}\")\n",
    "                        \n",
    "                        # Save current configuration results.\n",
    "                        results.append({\n",
    "                            \"Regularization\": reg_name,\n",
    "                            \"Learning_Rate\": lr,\n",
    "                            \"GD_Method\": method,\n",
    "                            \"Use_Momentum\": use_mom,\n",
    "                            \"Initialization\": init_method,\n",
    "                            \"Degree\": degree if reg_name == \"Polynomial\" else None,\n",
    "                            \"CV_MSE\": avg_mse,\n",
    "                            \"CV_R2\": avg_r2\n",
    "                        })\n",
    "                        \n",
    "                        # Track best model (by highest average CV R2).\n",
    "                        if avg_r2 > best_cv_r2:\n",
    "                            best_cv_r2 = avg_r2\n",
    "                            best_model = model\n",
    "                            best_config = results[-1]\n",
    "                            if reg_name == \"Polynomial\":\n",
    "                                best_poly = poly\n",
    "                        print(f\"Completed run: {run_name} => CV R2: {avg_r2:.4f}\")\n",
    "\n",
    "# --- Final Results ---\n",
    "results_df = pd.DataFrame(results)\n",
    "results_df = results_df.sort_values(by=\"CV_R2\", ascending=False).reset_index(drop=True)\n",
    "print(\"Final Results:\")\n",
    "print(results_df)\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 90,
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Best CV MSE: 0.08656958932807753\n",
      "Best CV R2: 0.8765351975465576\n"
     ]
    }
   ],
   "source": [
    "# Assuming best_config is a dictionary holding the best run's parameters and metrics\n",
    "best_cv_mse = best_config[\"CV_MSE\"]\n",
    "best_cv_r2  = best_config[\"CV_R2\"]\n",
    "\n",
    "print(\"Best CV MSE:\", best_cv_mse)\n",
    "print(\"Best CV R2:\", best_cv_r2)\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 91,
   "metadata": {},
   "outputs": [
    {
     "data": {
      "image/png": "iVBORw0KGgoAAAANSUhEUgAAA+UAAAHUCAYAAABceomrAAAAOnRFWHRTb2Z0d2FyZQBNYXRwbG90bGliIHZlcnNpb24zLjEwLjAsIGh0dHBzOi8vbWF0cGxvdGxpYi5vcmcvlHJYcgAAAAlwSFlzAAAPYQAAD2EBqD+naQAA3CxJREFUeJzs3Xlcjen/P/DXaV9OnTYtTBSNFJHEUOhYGxkfjW1mGCS7kXWYaTCY0GCMbcaW+ZYsQzOWn6xjKbJMlHVIqNCQyaDTQqnO9fvDp/vjqEiiGV7Px+N+fLuv67qv633uM77f7/tc133dMiGEABERERERERG9dlrVHQARERERERHR24pJOREREREREVE1YVJOREREREREVE2YlBMRERERERFVEyblRERERERERNWESTkRERERERFRNWFSTkRERERERFRNmJQTERERERERVRMm5URERERERETVhEk5ERERaYiIiIBMJivz+Pzzz1/JmBcvXsSMGTNw7dq1V9L/y7h27RpkMhm+++676g6l0o4dO4YZM2YgKyurukMhIqKn6FR3AERERPTPFB4ejgYNGmiU1axZ85WMdfHiRcycORNKpRIODg6vZIy32bFjxzBz5kwEBATAzMysusMhIqInMCknIiKiMjVq1Aienp7VHcZLKSwshEwmg47O2/n/8jx8+BAGBgbVHQYRET0Dl68TERFRpWzatAmtWrWCsbEx5HI5fH19cfr0aY02CQkJ+Pjjj+Hg4ABDQ0M4ODjgk08+wfXr16U2ERER6N27NwCgXbt20lL5iIgIAICDgwMCAgJKja9UKqFUKqXz2NhYyGQyrF27FhMnTkStWrWgr6+Pq1evAgD279+PDh06wNTUFEZGRvD29saBAwcq9dlLlvgfPHgQQ4cOhaWlJUxNTTFgwADk5eXh9u3b6NOnD8zMzGBnZ4fPP/8chYWF0vUlS+LnzZuH2bNno3bt2jAwMICnp2eZMR05cgQdOnSAiYkJjIyM4OXlhZ07d5YZ02+//YbAwEDUqFEDRkZGCA4OxqRJkwAAjo6O0v2NjY0F8Ph77Ny5M+zs7GBoaAgXFxd8+eWXyMvL0+g/ICAAcrkcV69ehZ+fH+RyOezt7TFx4kQUFBRotC0oKMA333wDFxcXGBgYwNLSEu3atcOxY8ekNkIILFu2DO7u7jA0NIS5uTl69eqF1NTUSn0nRET/VkzKiYiIqEzFxcUoKirSOErMmTMHn3zyCVxdXREVFYW1a9ciJycHbdq0wcWLF6V2165dg7OzMxYtWoS9e/di7ty5yMjIQPPmzfH3338DALp27Yo5c+YAAH788UccP34cx48fR9euXSsVd3BwMG7cuIEVK1YgOjoa1tbWWLduHTp37gxTU1OsWbMGUVFRsLCwgK+vb6UTcwAYMmQIFAoFNm7ciKlTp2LDhg0YOnQounbtiiZNmuDXX3/FwIEDsWDBAixdurTU9T/88AP27NmDRYsWYd26ddDS0kKXLl1w/Phxqc2hQ4fQvn17qFQq/PTTT/j5559hYmKCbt26YdOmTaX6DAwMhK6uLtauXYtff/0VI0eORFBQEABgy5Yt0v318PAAAFy5cgV+fn746aefsGfPHowbNw5RUVHo1q1bqb4LCwvxn//8Bx06dMD/+3//D4GBgVi4cCHmzp0rtSkqKkKXLl0QEhKCDz74AFu3bkVERAS8vLxw48YNqd3w4cMxbtw4dOzYEdu2bcOyZctw4cIFeHl54a+//qr0d0JE9K8jiIiIiJ4QHh4uAJR5FBYWihs3bggdHR0RFBSkcV1OTo6wtbUVffr0KbfvoqIikZubK4yNjcXixYul8l9++UUAEDExMaWuqVOnjhg4cGCpch8fH+Hj4yOdx8TECACibdu2Gu3y8vKEhYWF6Natm0Z5cXGxaNKkiWjRosUz7oYQaWlpAoCYP3++VFZyj56+B/7+/gKA+P777zXK3d3dhYeHR6k+a9asKR4+fCiVZ2dnCwsLC9GxY0eprGXLlsLa2lrk5ORIZUVFRaJRo0binXfeEWq1WiOmAQMGlPoM8+fPFwBEWlraMz+rWq0WhYWF4tChQwKAOHv2rFQ3cOBAAUBERUVpXOPn5yecnZ2l88jISAFAhIWFlTvO8ePHBQCxYMECjfL09HRhaGgoJk+e/Mw4iYjeJJwpJyIiojJFRkbi5MmTGoeOjg727t2LoqIiDBgwQGMW3cDAAD4+PtKyaADIzc3FF198AScnJ+jo6EBHRwdyuRx5eXlISkp6JXH37NlT4/zYsWO4d+8eBg4cqBGvWq3G+++/j5MnT5Zaql1RH3zwgca5i4sLAJSa5XdxcdFYsl+iR48eGs98l8yAHz58GMXFxcjLy0N8fDx69eoFuVwutdPW1kb//v3x559/Ijk5+Zmf/3lSU1PRt29f2NraQltbG7q6uvDx8QGAUt+RTCYrNYPeuHFjjc+2e/duGBgYIDAwsNwxd+zYAZlMhk8//VTjO7G1tUWTJk00/hsiInrTvZ27nhAREdFzubi4lLnRW8nS4ubNm5d5nZbW/37z79u3Lw4cOIBp06ahefPmMDU1hUwmg5+fHx4+fPhK4razsysz3l69epV7zb1792BsbPzCY1lYWGic6+nplVuen59f6npbW9syyx49eoTc3Fzk5ORACFHqMwH/2wn/7t27GuVltS1Pbm4u2rRpAwMDA8yaNQv169eHkZER0tPT0aNHj1LfkZGRUamN4/T19TU+2507d1CzZk2N/w6e9tdff0EIARsbmzLr69atW+HPQET0b8eknIiIiF6IlZUVAODXX39FnTp1ym2nUqmwY8cOTJ8+HV9++aVUXlBQgHv37lV4PAMDg1IbiQHA33//LcXyJJlMVma8S5cuRcuWLcsco7zk8FW7fft2mWV6enqQy+XQ0dGBlpYWMjIySrW7desWAJS6B09//mc5ePAgbt26hdjYWGl2HMBLvc+8Ro0aOHLkCNRqdbmJuZWVFWQyGeLi4qCvr1+qvqwyIqI3FZNyIiIieiG+vr7Q0dFBSkrKM5dKy2QyCCFKJVirV69GcXGxRllJm7Jmzx0cHHDu3DmNssuXLyM5ObnMpPxp3t7eMDMzw8WLFzF69Ojntn+dtmzZgvnz50uzzzk5OYiOjkabNm2gra0NY2NjvPfee9iyZQu+++47GBoaAgDUajXWrVuHd955B/Xr13/uOOXd35IE/unvaOXKlZX+TF26dMHPP/+MiIiIcpewf/DBB/j2229x8+ZN9OnTp9JjERG9CZiUExER0QtxcHDAN998gylTpiA1NRXvv/8+zM3N8ddff+HEiRMwNjbGzJkzYWpqirZt22L+/PmwsrKCg4MDDh06hJ9++glmZmYafTZq1AgAsGrVKpiYmMDAwACOjo6wtLRE//798emnn2LUqFHo2bMnrl+/jnnz5qFGjRoVilcul2Pp0qUYOHAg7t27h169esHa2hp37tzB2bNncefOHSxfvryqb1OFaGtro1OnTpgwYQLUajXmzp2L7OxszJw5U2oTGhqKTp06oV27dvj888+hp6eHZcuW4Y8//sDPP/9coZlxNzc3AMDixYsxcOBA6OrqwtnZGV5eXjA3N8eIESMwffp06OrqYv369Th79mylP9Mnn3yC8PBwjBgxAsnJyWjXrh3UajXi4+Ph4uKCjz/+GN7e3hg2bBgGDRqEhIQEtG3bFsbGxsjIyMCRI0fg5uaGkSNHVjoGIqJ/E270RkRERC8sODgYv/76Ky5fvoyBAwfC19cXkydPxvXr19G2bVup3YYNG9CuXTtMnjwZPXr0QEJCAvbt2weFQqHRn6OjIxYtWoSzZ89CqVSiefPmiI6OBvD4ufR58+Zh7969+OCDD7B8+XIsX768QjPEJT799FPExMQgNzcXw4cPR8eOHTF27FicOnUKHTp0qJqbUgmjR49Gp06dMGbMGPTt2xdFRUXYuXMnvL29pTY+Pj44ePAgjI2NERAQgI8//hgqlQrbt2/HRx99VKFxlEolgoODER0djdatW6N58+ZITEyEpaUldu7cCSMjI3z66acIDAyEXC4v81VrFaWjo4Ndu3YhODgYW7duRffu3TFgwAAcOXJE43GHlStX4ocffsDhw4fx8ccfo2vXrvj666+Rl5eHFi1aVHp8IqJ/G5kQQlR3EERERERvk2vXrsHR0RHz58/H559/Xt3hEBFRNeJMOREREREREVE1YVJOREREREREVE24fJ2IiIiIiIiomnCmnIiIiIiIiKiaMCknIiIiIiIiqiZMyomIiIiIiIiqiU51B0D0JlGr1bh16xZMTEwgk8mqOxwiIiIiIqomQgjk5OSgZs2a0NIqfz6cSTlRFbp16xbs7e2rOwwiIiIiIvqHSE9PxzvvvFNuPZNyoipkYmIC4PE/PFNT02qOhoiIiIiIqkt2djbs7e2lHKE8TMqJqlDJknVTU1Mm5URERERE9NzHWrnRGxEREREREVE1YVJOREREREREVE2YlBMRERERERFVEyblRERERERERNWESTkRERERERFRNWFSTkRERERERFRNmJQTERERERERVRMm5URERERERETVhEk5ERERERERUTVhUk5ERERERERUTZiUExEREREREVUTJuVERERERERE1YRJOREREREREVE1YVJOREREREREVE10qjsAojeRQlHdERARERERvV2EqO4IKocz5UT/dfjwYXTr1g01a9aETCbDtm3bqjskIiIiIiJ6wzEpJ/qvvLw8NGnSBD/88EN1h0JERERERG8JLl8n+q8uXbqgS5cu1R0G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iKiiXmimPDU1FUIIdOvWDZs2bcKuXbsgk8nw9ddfIykpCdHR0ejUqdOripX+pZo2bYomTZogMjISp06dwvnz56UN49RqNWbOnIkzZ85Ix/nz53HlyhUYGBjg+vXr8PPzk575TkxMxI8//ggAGo9KGBoaQiaTvXSsOTk5eP/99yGXy7F161bo6uo+s72+vj5MTU01DiIiIiIioop6oZnyd999FxkZGbC2toavry/+7//+D1evXoWtre2rio/eEEOGDMHChQtx8+ZNdOzYUZpN9vDwQHJycpl7FABAQkICioqKsGDBAmhpPf4N6eml61UlOzsbvr6+0NfXx/bt22FgYPBKxiEiIiIiIirxQjPlQgiN8927d+PBgwdVGhC9mfr164ebN28iLCwMgYGBUvnXX3+NyMhIzJgxAxcuXEBSUhI2bdqEqVOnAgDq1auHoqIiLF26FKmpqVi7dm2FNml7UTk5OejcuTPy8vLw008/ITs7G7dv38bt27dRXFxc5eMREREREREBldzorcTTSTpReUxNTdGzZ0/I5XL4+/tL5b6+vtixYwf27duH5s2bo2XLlvj+++9Rp04dAIC7uzu+//57zJ07F40aNcL69esRGhpa5fElJiYiPj4e58+fh5OTE+zs7KQjPT39hftTqao8RCIiIiIiegPJxAtk1tra2rh9+zZq1KgBADAxMcG5c+fg6Oj4ygKkN0enTp3g4uKCJUuWVHcor0x2djYUCoX0OjUiIiIiIno7VTQ3eKFnyoUQCAgIgL6+PgAgPz8fI0aMKPX6qS1btlQiZHpT3bt3D7/99hsOHjyIH374obrDISIiIiIi+sd4oaR84MCBGueffvpplQZDbyYPDw/cv38fc+fOhbOz82sZ89q1a3B0dMTp06fh7u7+WsZ8kkIB8OkOIiIiIiJ6nhdavk70b1FcXIw7d+7AysoKOjov9NvTSylZogKoIASXrxMRERERva1eyfJ1oooqLi6GTCaTXmP2umlra/NVfURERERE9I9XPRkTvTaRkZGwtLREQUGBRnnPnj0xYMAA6Tw6OhrNmjWDgYEB6tati5kzZ6KoqEiq//777+Hm5gZjY2PY29tj1KhRyM3NleojIiJgZmaGHTt2wNXVFfr6+rh+/XqZMV28eBF+fn6Qy+WwsbFB//798ffff0v1SqUSY8aMweTJk2FhYQFbW1vMmDFDo49Lly6hdevWMDAwgKurK/bv3w+ZTIZt27YBeLx8XSaT4cyZMwCA2NhYyGQyHDhwAJ6enjAyMoKXlxeSk5M1+n3efSAiIiIiIqpKTMrfcL1790ZxcTG2b98ulf3999/YsWMHBg0aBADYu3cvPv30U4wZMwYXL17EypUrERERgdmzZ0vXaGlpYcmSJfjjjz+wZs0aHDx4EJMnT9YY68GDBwgNDcXq1atx4cIFWFtbl4onIyMDPj4+cHd3R0JCAvbs2YO//voLffr00Wi3Zs0aGBsbIz4+HvPmzcM333yDffv2AQDUajX8/f1hZGSE+Ph4rFq1ClOmTKnQ/ZgyZQoWLFiAhIQE6OjoaLwzvSL34WkFBQXIzs7WOIiIiIiIiCpM0Btv5MiRokuXLtL5okWLRN26dYVarRZCCNGmTRsxZ84cjWvWrl0r7Ozsyu0zKipKWFpaSufh4eECgDhz5swzY5k2bZro3LmzRll6eroAIJKTk4UQQvj4+IjWrVtrtGnevLn44osvhBBC7N69W+jo6IiMjAypft++fQKA2Lp1qxBCiLS0NAFAnD59WgghRExMjAAg9u/fL12zc+dOAUA8fPiw0vdh+vTpAkAZh+qZ94GIiIiIiN5sKpVKABAq1bNzAz5T/hYYOnQomjdvjps3b6JWrVoIDw9HQEAAZDIZACAxMREnT57UmBEuLi5Gfn4+Hjx4ACMjI8TExGDOnDm4ePEisrOzUVRUhPz8fOTl5UmvxNPT00Pjxo2fGUtiYiJiYmIgl8tL1aWkpKB+/foAUKofOzs7ZGZmAgCSk5Nhb2+v8cx4ixYtKnQvnuzXzs4OAJCZmYnatWtX6D48LTg4GBMmTJDOs7OzYW9vX6FYiIiIiIiImJS/BZo2bYomTZogMjISvr6+OH/+PKKjo6V6tVqNmTNnokePHqWuNTAwwPXr1+Hn54cRI0YgJCQEFhYWOHLkCAYPHozCwkKpraGhoZTol0etVqNbt26YO3duqbqSJBkAdHV1NepkMhnUajUAQAjx3HHK82S/JX2U9Pu8+1AWfX196OvrVyoWIiIiIiIiJuVviSFDhmDhwoW4efMmOnbsqDGb6+HhgeTkZDg5OZV5bUJCAoqKirBgwQJpN/WoqKhKxeHh4YHNmzfDwcGh0q8qa9CgAW7cuIG//voLNjY2AICTJ09Wqq+nY3vWfSAiIiIiIqpq3OjtLdGvXz/cvHkTYWFhGpubAcDXX3+NyMhIzJgxAxcuXEBSUhI2bdqEqVOnAgDq1auHoqIiLF26FKmpqVi7di1WrFhRqTg+++wz3Lt3D5988glOnDiB1NRU/PbbbwgMDERxcXGF+ujUqRPq1auHgQMH4ty5czh69Ki00VtlZ9CB598HIiIiIiKiqsak/C1hamqKnj17Qi6Xw9/fX6PO19cXO3bswL59+9C8eXO0bNkS33//PerUqQMAcHd3x/fff4+5c+eiUaNGWL9+PUJDQysVR82aNXH06FEUFxfD19cXjRo1wtixY6FQKCr8TnNtbW1s27YNubm5aN68OYYMGSIlzuUtM6+I592HF6FSVToMIiIiIiJ6i8iEEKK6g6DXo1OnTnBxccGSJUuqO5Qqd/ToUbRu3RpXr15FvXr1qi2O7OxsKBQKqFQqmJqaVlscRERERERUvSqaG3Cm/DUJCAgoNUP9uty7dw8bN27EwYMH8dlnn1VLDC/CwcEBixYtemabrVu3Yt++fbh27Rr279+PYcOGwdvbWyMhVyqVGDdu3KsNthwKRbUMS0RERERE/zLc6O01Wbx4MV71ooRr167B0dERp0+fhru7u1Tu4eGB+/fvY+7cuXB2dn6lMVSFkydPSq9ZK09OTg4mT56M9PR0WFlZoWPHjliwYIFGmy1btpTaxZ2IiIiIiOifhMvX3yDlJeVPe/ToEfT09F5fYG+RkiUqgApCcPk6EREREdHbisvXK0gIgXnz5qFu3bowNDREkyZN8Ouvv0r1sbGxkMlkOHDgADw9PWFkZAQvLy8kJydr9DNr1ixYW1vDxMQEQ4YMwZdffqmRGD+9fF2pVGLMmDGYPHkyLCwsYGtrixkzZmj0qVKpMGzYMFhbW8PU1BTt27fH2bNny/0sjo6OAB6/l1wmk0GpVGqMHRoaipo1a6J+/foAgHXr1sHT0xMmJiawtbVF3759kZmZ+UKf/ezZs2jXrh1MTExgamqKZs2aISEhAQAQEREBMzMz7NixA87OzjAyMkKvXr2Ql5eHNWvWwMHBAebm5ggKCtLYef3p5eszZsxA7dq1oa+vj5o1a2LMmDFS3bJly/Duu+/CwMAANjY26NWrl8Y9fnL5+v379zFgwACYm5vDyMgIXbp0wZUrV6T6knj37t0LFxcXyOVyvP/++8jIyCj3nhMREREREb2Mtz4pnzp1KsLDw7F8+XJcuHAB48ePx6effopDhw5ptJsyZQoWLFiAhIQE6OjoaLxWbP369Zg9ezbmzp2LxMRE1K5dG8uXL3/u2GvWrIGxsTHi4+Mxb948fPPNN9i3bx+Axz8WdO3aFbdv38auXbuQmJgIDw8PdOjQAffu3SuzvxMnTgAA9u/fj4yMDGzZskWqO3DgAJKSkrBv3z7s2LEDwOMZ85CQEJw9exbbtm1DWloaAgICSvX7rM/er18/vPPOOzh58iQSExPx5ZdfaiwZf/DgAZYsWYKNGzdiz549iI2NRY8ePbBr1y7s2rULa9euxapVqzR+CHnSr7/+ioULF2LlypW4cuUKtm3bBjc3NwCP358+ZswYfPPNN0hOTsaePXvQtm3bcu93QEAAEhISsH37dhw/fhxCCPj5+aGwsFAj3u+++w5r167F4cOHcePGDXz++efl9llQUIDs7GyNg4iIiIiIqMLEWyw3N1cYGBiIY8eOaZQPHjxYfPLJJ0IIIWJiYgQAsX//fql+586dAoB4+PChEEKI9957T3z22WcafXh7e4smTZpI5wMHDhTdu3eXzn18fETr1q01rmnevLn44osvhBBCHDhwQJiamor8/HyNNvXq1RMrV64s8/OkpaUJAOL06dMa5QMHDhQ2NjaioKCgnDvx2IkTJwQAkZOTU+HPbmJiIiIiIsrsLzw8XAAQV69elcqGDx8ujIyMpDGEEMLX11cMHz5cOq9Tp45YuHChEEKIBQsWiPr164tHjx6V6n/z5s3C1NRUZGdnlzm+j4+PGDt2rBBCiMuXLwsA4ujRo1L933//LQwNDUVUVFS58f7444/CxsamzP6FEGL69OkCQBmHqtxriIiIiIjozadSqQQAoVI9Ozd4q2fKL168iPz8fHTq1AlyuVw6IiMjkZKSotG2cePG0t92dnYAIC31Tk5ORosWLTTaP31elif7LOm3pM/ExETk5ubC0tJSI7a0tLRSsVWEm5tbqefIT58+je7du6NOnTowMTGRlrvfuHGj3Dif/uwTJkzAkCFD0LFjR3z77belYjMyMtLYEd3GxgYODg6Qy+UaZU8um39S79698fDhQ9StWxdDhw7F1q1bUVRUBODxK97q1KmDunXron///li/fj0ePHhQZj9JSUnQ0dHBe++9J5VZWlrC2dkZSUlJ5cb75HdSluDgYKhUKulIT08vty3R/2/v3uN6vv//8d+eRcdXvTropOWQSCFJIYcOloWN+jhu7xzCMqKGOc5GiMaG2JxthZnD5vAmOaucNhRNIyGlZnnbHAqR6vX4/eHX8+ulUGSvWbfr5fK8XHo+Ho/n43F/Pp/bLru/no/n40lERERE9LQanZSrVCoAwK5du5Camipv58+fLzed+skp2ZIkqR3/ZFkZUYn1855eGVySJLlPlUoFGxsbtbhSU1ORkZGBCRMmVOEsH3t6NfP79+/jnXfegUKhwPfff49Tp05h27ZtAB5Pa39WnE+fe0REBM6dO4d3330Xhw4dgrOzs9zPs87xeef9NDs7O2RkZGDJkiXQ19dHaGgovLy8UFxcDCMjI5w+fRobNmyAjY0Npk2bhpYtW+LOnTvl+nnW/RBCqN27imJ73r3U1dWFsbGx2kZERERERFRZNTopd3Z2hq6uLnJycuDg4KC22dnZVbofR0dH+X3uMmWLnb0sNzc3XL9+HbVq1SoXW506dSo8puxJ+JOLpj3LhQsX8Ndff+GLL75Ap06d0LRp0+c+EX6eJk2aYOzYsdi3bx969eqFmJiYl+rnWfT19dGzZ08sXrwYiYmJ+Pnnn5GWlgYAqFWrFvz8/DBv3jycPXsW2dnZOHToULk+nJ2dUVJSghMnTshlN2/exMWLF+Hk5FSt8RIREREREVVWjf5OuZGREcaPH4+xY8dCpVKhY8eOKCgowPHjx6FQKDB48OBK9RMWFoaQkBC4u7ujffv22LRpE86ePQt7e/uXjs3Pzw+enp4IDAyUvy/+xx9/ID4+HoGBgXB3dy93jKWlJfT19bFnzx689dZb0NPT+/8/z1VevXr1oKOjg6+//hojRozAb7/9hlmzZlUpxgcPHmDChAno06cPGjZsiN9//x2nTp1C7969X+qcKxIbG4vS0lK0bdsWBgYGWLduHfT19VG/fn3ExcXhypUr8PLygqmpKeLj46FSqSr8Fnvjxo0REBCAkJAQrFixAkZGRpg8eTJsbW0REBBQbfESERERERFVRY1+Ug4As2bNwrRp0xAVFQUnJyf4+/tj586d8ufFKiMoKAhTpkzB+PHj4ebmJq9irqen99JxSZKE+Ph4eHl5YejQoWjSpAnef/99ZGdnw8rKqsJjatWqhcWLF2PFihWoW7fuc5NNCwsLxMbG4scff4SzszO++OILfPXVV1WKUVtbGzdv3sSgQYPQpEkT9OvXD926dcOMGTOq1M/zmJiYYNWqVejQoQNcXFxw8OBB7Ny5E+bm5jAxMcHWrVvRuXNnODk5Yfny5diwYQOaNWtWYV8xMTFo3bo13nvvPXh6ekIIgfj4+HJT1qtDfn61d0lERERERP9CkqjMy89UZV26dIG1tTXWrVun6VDob1RQUAClUon8/Hy+X05EREREVINVNjeo0dPXq0thYSGWL18Of39/aGtrY8OGDThw4ID8zXEiIiIiIiKiitT46evVoWyqeadOndC6dWvs2LEDfn5+6NevHyRJQmpqarWMExERAVdX12rp659MkiRs3779lftp0KABoqOjX7kfIiIiIiKi14VPyquBvr4+Dhw4IO/v3r0bAQEBSExMhL29/TNXS69uiYmJ8PX1xe3bt2FiYvK3jPk65OXlwdTU9JX7OXXqVLlPwREREREREf2TMCl/DTIzM2FjY4P27dtrOpQKPXr0SP582j+RtbV1tfRjYWFRLf0QERERERG9Lpy+Xs2Cg4MRFhaGnJwcSJKEBg0aAKh4KrWrqysiIiLk/fz8fAwfPhyWlpYwNjZG586d8euvv1Zq3OzsbPj6+gIATE1NIUkSgoODAQA+Pj4YPXo0xo0bhzp16qBLly4AgAULFqBFixYwNDSEnZ0dQkNDce/ePbnP2NhYmJiYYO/evXBycoJCoUDXrl2Rl5cnt0lMTESbNm1gaGgIExMTdOjQAVevXgXw/6bbf/fdd6hXrx4UCgVGjhyJ0tJSzJs3D9bW1rC0tMTs2bPVzuXJ6euPHj3C6NGjYWNjAz09PTRo0ABRUVFy24iICNSrVw+6urqoW7cuwsPD5bqnr3lOTg4CAgKgUChgbGyMfv364X//+59aX66urli3bh0aNGgApVKJ999/H3fv3q3UPSAiIiIiIqoqPimvZosWLUKjRo2wcuVKnDp1Ctra2pU6TgiBd999F2ZmZoiPj4dSqcSKFSvw9ttv4+LFizAzM3vu8XZ2dtiyZQt69+6NjIwMGBsbQ19fX65fs2YNRo4ciWPHjqFswX0tLS0sXrwYDRo0QFZWFkJDQzFx4kQsXbpUPq6wsBBfffUV1q1bBy0tLQwYMADjx4/H+vXrUVJSgsDAQISEhGDDhg149OgRTp48CUmS5OMzMzOxe/du7NmzB5mZmejTpw+ysrLQpEkTJCUl4fjx4xg6dCjefvtttGvXrtx5LV68GDt27MDmzZtRr1495ObmIjc3FwDw008/YeHChdi4cSOaNWuG69evP/NHDCEEAgMDYWhoiKSkJJSUlCA0NBT9+/dHYmKiWrzbt29HXFwcbt++jX79+uGLL74o98NBmaKiIhQVFcn7BQUFz71PRERERERET2JSXs2USiWMjIygra1dpWnYCQkJSEtLw40bN6CrqwsA+Oqrr7B9+3b89NNPGD58+HOP19bWlhN3S0vLcu+UOzg4YN68eWplY8aMkf9u2LAhZs2ahZEjR6ol5cXFxVi+fDkaNWoEABg9ejRmzpwJ4HECmp+fj/fee0+ud3JyUhtDpVLhu+++g5GREZydneHr64uMjAzEx8dDS0sLjo6OmDt3LhITEytMynNyctC4cWN07NgRkiShfv36anXW1tbw8/ND7dq1Ua9ePbRp06bC63PgwAGcPXsWWVlZsLOzAwCsW7cOzZo1w6lTp+Dh4SHHGxsbCyMjIwDAwIEDcfDgwWcm5VFRUdX6XXYiIiIiIqpZOH39HyIlJQX37t2Dubk5FAqFvGVlZSEzM/OV+3d3dy9XlpCQgC5dusDW1hZGRkYYNGgQbt68ifv378ttDAwM5IQbAGxsbHDjxg0AgJmZGYKDg+Hv748ePXpg0aJFalPbgcdTyMsSXACwsrKCs7MztLS01MrK+nxacHAwUlNT4ejoiPDwcOzbt0+u69u3Lx48eAB7e3uEhIRg27ZtKCkpqbCf9PR02NnZyQk5ADg7O8PExATp6enPjPfJ863IlClTkJ+fL29lT/GJiIiIiIgqg0n530RLS0ueNl6muLhY/lulUsHGxgapqalqW0ZGBiZMmPDK4z+9CvnVq1fRvXt3NG/eHFu2bEFKSgqWLFlSLq7atWurHSdJktp5xMTE4Oeff0b79u2xadMmNGnSBL/88stzj6+oTKVSVRi3m5sbsrKyMGvWLDx48AD9+vVDnz59ADyesp+RkYElS5ZAX18foaGh8PLyUou/jBBCbVr9s8qrEhsA6OrqwtjYWG0jIiIiIiKqLE5f/5tYWFioPUUuKChAVlaWvO/m5obr16+jVq1a8uJwVVW2onppaekL2yYnJ6OkpATz58+Xn1pv3rz5pcZt1aoVWrVqhSlTpsDT0xM//PBDhVPRX5axsTH69++P/v37o0+fPujatStu3boFMzMz6Ovro2fPnujZsydGjRqFpk2bIi0tDW5ubmp9ODs7IycnB7m5ufLT8vPnzyM/P7/clHsiIiIiIqK/C5Pyv0nnzp0RGxuLHj16wNTUFJ9//rnaInB+fn7w9PREYGAg5s6dC0dHR/zxxx+Ij49HYGBghdPPn1a/fn1IkoS4uDh0794d+vr6UCgUFbZt1KgRSkpK8PXXX6NHjx44duwYli9fXqVzysrKwsqVK9GzZ0/UrVsXGRkZuHjxIgYNGlSlfp5n4cKFsLGxgaurK7S0tPDjjz/C2toaJiYmiI2NRWlpKdq2bQsDAwOsW7cO+vr6au+dl/Hz84OLiwuCgoIQHR0tL/Tm7e1dqWtLRERERET0OnD6+t9kypQp8PLywnvvvYfu3bsjMDBQ7V1tSZIQHx8PLy8vDB06FE2aNMH777+P7OxsWFlZVWoMW1tbzJgxA5MnT4aVlRVGjx79zLaurq5YsGAB5s6di+bNm2P9+vVqnxqrDAMDA1y4cAG9e/dGkyZNMHz4cIwePRofffRRlfp5HoVCgblz58Ld3R0eHh7Izs6WF4kzMTHBqlWr0KFDB7i4uODgwYPYuXMnzM3Ny/VT9pk1U1NTeHl5wc/PD/b29ti0aVO1xUpERERERFRVknj6RWciemkFBQVQKpXIz8/n++VERERERDVYZXMDPiknIiIiIiIi0hAm5fSPUzbV/FU1aNAA0dHRr9wPERERERHR68KF3v5FEhMT4evri9u3b8PExETT4by0vLw8mJqavnI/p06dKvcpOCIiIiIion8SJuVvoNLSUkiSJH/KrKoePXokfz7tn8ja2rpa+rGwsKiWfoiIiIiIiF4XTl9/BWvXroW5uTmKiorUynv37q32WbCdO3eidevW0NPTg729PWbMmIGSkhK5fsGCBWjRogUMDQ1hZ2eH0NBQ3Lt3T66PjY2FiYkJ4uLi4OzsDF1dXVy9elVtzOzsbPj6+gIATE1NIUkSgoODAQA+Pj4YPXo0xo0bhzp16qBLly5VGnfv3r1wcnKCQqFA165d1b63npiYiDZt2sDQ0BAmJibo0KGDHFtERARcXV3x3XffoV69elAoFBg5ciRKS0sxb948WFtbw9LSErNnz1Y7lyenrz969AijR4+GjY0N9PT00KBBA7VV4iMiIlCvXj3o6uqibt26CA8Pl+uenr6ek5ODgIAAKBQKGBsbo1+/fvjf//6n1perqyvWrVuHBg0aQKlU4v3338fdu3efvvWyoqIiFBQUqG1ERERERESVxaT8FfTt2xelpaXYsWOHXPbXX38hLi4OQ4YMAQDs3bsXAwYMQHh4OM6fP48VK1YgNjZWLRHV0tLC4sWL8dtvv2HNmjU4dOgQJk6cqDZWYWEhoqKisHr1apw7dw6WlpZq9XZ2dtiyZQsAICMjA3l5eVi0aJFcv2bNGtSqVQvHjh3DihUrqjTuV199hXXr1uHw4cPIycnB+PHjAQAlJSUIDAyEt7c3zp49i59//hnDhw+HJEny8ZmZmdi9ezf27NmDDRs24LvvvsO7776L33//HUlJSZg7dy4+++wz/PLLLxVe48WLF2PHjh3YvHkzMjIy8P3336NBgwYAgJ9++gkLFy7EihUrcOnSJWzfvh0tWrSosB8hBAIDA3Hr1i0kJSVh//79yMzMRP/+/dXaZWZmYvv27YiLi0NcXBySkpLwxRdfVNgnAERFRUGpVMqbnZ3dM9sSERERERGVI+iVjBw5UnTr1k3ej46OFvb29kKlUgkhhOjUqZOYM2eO2jHr1q0TNjY2z+xz8+bNwtzcXN6PiYkRAERqaupzY0lISBAAxO3bt9XKvb29haur6wvP5VnjXr58WS5bsmSJsLKyEkIIcfPmTQFAJCYmVtjf9OnThYGBgSgoKJDL/P39RYMGDURpaalc5ujoKKKiouR9AGLbtm1CCCHCwsJE586d5ev5pPnz54smTZqIR48eVTh+/fr1xcKFC4UQQuzbt09oa2uLnJwcuf7cuXMCgDh58uQz450wYYJo27Zthf0LIcTDhw9Ffn6+vOXm5goAIj8//5nHEBERERHRv19+fn6lcgM+KX9FISEh2LdvH65duwYAiImJQXBwsPy0OCUlBTNnzoRCoZC3kJAQ5OXlobCwEACQkJCALl26wNbWFkZGRhg0aBBu3ryJ+/fvy+Po6OjAxcXlpeN0d3cvV1aZcQ0MDNCoUSN538bGBjdu3AAAmJmZITg4GP7+/ujRowcWLVqkNrUdeDyF3MjISN63srKCs7Oz2vvwVlZWcp9PCw4ORmpqKhwdHREeHo59+/bJdX379sWDBw9gb2+PkJAQbNu2Te21gCelp6fDzs5O7Um2s7MzTExMkJ6e/sx4nzzfiujq6sLY2FhtIyIiIiIiqiwm5a+oVatWaNmyJdauXYvTp08jLS1NfpcbAFQqFWbMmIHU1FR5S0tLw6VLl6Cnp4erV6+ie/fuaN68ObZs2YKUlBQsWbIEAFBcXCz3o6+vrzYtvKqeXoW8suPWrl1b7ThJkiCEkPdjYmLw888/o3379ti0aROaNGmiNhW9ouMrKlOpVBXG7ebmhqysLMyaNQsPHjxAv3790KdPHwCPp+xnZGRgyZIl0NfXR2hoKLy8vNTiLyOEqPD6PV1eldiIiIiIiIheFVdfrwYffvghFi5ciGvXrsHPz0/taaybmxsyMjLg4OBQ4bHJyckoKSnB/Pnz5afHmzdvfqk4ylZULy0tfWHb6hy3VatWaNWqFaZMmQJPT0/88MMPaNeu3Uv1VRFjY2P0798f/fv3R58+fdC1a1fcunULZmZm0NfXR8+ePdGzZ0+MGjUKTZs2RVpaGtzc3NT6cHZ2Rk5ODnJzc+X7c/78eeTn58PJyanaYiUiIiIiIqoKJuXVICgoCOPHj8eqVauwdu1atbpp06bhvffeg52dHfr27QstLS2cPXsWaWlpiIyMRKNGjVBSUoKvv/4aPXr0wLFjx7B8+fKXiqN+/fqQJAlxcXHo3r079PX1oVAoKmxbHeNmZWVh5cqV6NmzJ+rWrYuMjAxcvHhRbeX5V7Vw4ULY2NjA1dUVWlpa+PHHH2FtbQ0TExPExsaitLQUbdu2hYGBAdatWwd9fX3Ur1+/XD9+fn5wcXFBUFAQoqOjUVJSgtDQUHh7e1c4tZ+IiIiIiOjvwOnr1cDY2Bi9e/eGQqFAYGCgWp2/vz/i4uKwf/9+eHh4oF27dliwYIGcOLq6umLBggWYO3cumjdvjvXr16t98qsqbG1tMWPGDEyePBlWVlYYPXr0M9tWx7gGBga4cOECevfujSZNmmD48OEYPXo0Pvroo5eKvyIKhQJz586Fu7s7PDw8kJ2djfj4eGhpacHExASrVq1Chw4d4OLigoMHD2Lnzp0wNzcv10/ZZ9ZMTU3h5eUFPz8/2NvbY9OmTdUWKxERERERUVVJ4skXhOmldenSBU5OTli8eLGmQyENKigogFKpRH5+Phd9IyIiIiKqwSqbG3D6+iu6desW9u3bh0OHDuGbb77RdDhERERERET0BmFS/orc3Nxw+/ZtzJ07F46OjpoOh4iIiIiIiN4gTMpfUXZ2tqZDeCOUlpZCkiS175O/SYqLi8t9Lo2IiIiIiOhVvZkZEr20tWvXwtzcHEVFRWrlvXv3Vls1fefOnWjdujX09PRgb2+PGTNmoKSkRK5fsGABWrRoAUNDQ9jZ2SE0NBT37t2T62NjY2FiYoK4uDg4OztDV1cXV69erTCmpKQktGnTBrq6urCxscHkyZPlsXbu3AkTExP5W+GpqamQJAkTJkyQj//oo4/wwQcfqI27d+9eODk5QaFQoGvXrsjLy1MbMyYmBk5OTtDT00PTpk2xdOlSuS47OxuSJGHz5s3w8fGBnp4evv/++ypdZyIiIiIiospgUl7D9O3bF6WlpdixY4dc9tdffyEuLg5DhgwBAOzduxcDBgxAeHg4zp8/jxUrViA2NhazZ8+Wj9HS0sLixYvx22+/Yc2aNTh06BAmTpyoNlZhYSGioqKwevVqnDt3DpaWluXiuXbtGrp37w4PDw/8+uuvWLZsGb799ltERkYCALy8vHD37l2cOXMGwOMEvk6dOkhKSpL7SExMhLe3t9q4X331FdatW4fDhw8jJycH48ePl+tXrVqFqVOnYvbs2UhPT8ecOXPw+eefY82aNWqxTZo0CeHh4UhPT4e/v3+F17OoqAgFBQVqGxERERERUaUJqnFGjhwpunXrJu9HR0cLe3t7oVKphBBCdOrUScyZM0ftmHXr1gkbG5tn9rl582Zhbm4u78fExAgAIjU19bmxfPrpp8LR0VEeWwghlixZIhQKhSgtLRVCCOHm5ia++uorIYQQgYGBYvbs2UJHR0cUFBSIvLw8AUCkp6erjXv58mW1/qysrOR9Ozs78cMPP6jFMWvWLOHp6SmEECIrK0sAENHR0c+NXQghpk+fLgCU2/Lz8194LBERERER/Xvl5+dXKjfgk/IaKCQkBPv27cO1a9cAPJ7KHRwcDEmSAAApKSmYOXMmFAqFvIWEhCAvLw+FhYUAgISEBHTp0gW2trYwMjLCoEGDcPPmTdy/f18eR0dHBy4uLs+NJT09HZ6envLYANChQwfcu3cPv//+OwDAx8cHiYmJEELgyJEjCAgIQPPmzXH06FEkJCTAysoKTZs2lY83MDBAo0aN5H0bGxvcuHEDAPDnn38iNzcXw4YNUzu/yMhIZGZmqsXm7u7+wms5ZcoU5Ofny1tubu4LjyEiIiIiIirDhd5qoFatWqFly5ZYu3Yt/P39kZaWhp07d8r1KpUKM2bMQK9evcodq6enh6tXr6J79+4YMWIEZs2aBTMzMxw9ehTDhg1DcXGx3FZfX18t2a6IEKJcGyEEAMjlPj4++Pbbb/Hrr79CS0sLzs7O8Pb2RlJSEm7fvq02dR1AuQXZJEmS+yx7N33VqlVo27atWjttbW21fUNDw+fGDgC6urrQ1dV9YTsiIiIiIqKKMCmvoT788EMsXLgQ165dg5+fH+zs7OQ6Nzc3ZGRkwMHBocJjk5OTUVJSgvnz58urqW/evPml4nB2dsaWLVvUkvPjx4/DyMgItra2AP7fe+XR0dHw9vaGJEnw9vZGVFQUbt++jY8//rjS41lZWcHW1hZXrlxBUFDQS8VMRERERERUXTh9vYYKCgrCtWvXsGrVKgwdOlStbtq0aVi7di0iIiJw7tw5pKenY9OmTfjss88AAI0aNUJJSQm+/vprXLlyBevWrcPy5ctfKo7Q0FDk5uYiLCwMFy5cwH//+19Mnz4d48aNkxN+pVIJV1dXfP/99/Dx8QHwOFE/ffo0Ll68KJdVVkREBKKiorBo0SJcvHgRaWlpiImJwYIFC17qHIiIiIiIiF4Wk/IaytjYGL1794ZCoUBgYKBanb+/P+Li4rB//354eHigXbt2WLBgAerXrw8AcHV1xYIFCzB37lw0b94c69evR1RU1EvFYWtri/j4eJw8eRItW7bEiBEjMGzYMPkHgDK+vr4oLS2VE3BTU1M4OzvDwsICTk5OVRrzww8/xOrVqxEbG4sWLVrA29sbsbGxaNiw4UudAxERERER0cuSRNnLtlTjdOnSBU5OTli8eLGmQ/nXKCgogFKpRH5+PoyNjTUdDhERERERaUhlcwO+U14D3bp1C/v27cOhQ4fwzTffaDocIiIiIiKiGovT12sgNzc3fPTRR5g7dy4cHR1f61jBwcHlpse/DhcuXEC7du2gp6cHV1fXauu3QYMGiI6Orrb+iIiIiIiInsQn5TVQdnb23zbWokWL8He8ITF9+nQYGhoiIyMDCoXitY9HRERERERUHZiU02ulVCr/lnEyMzPx7rvvyovRERERERERvQk4fb2GEkJg3rx5sLe3h76+Plq2bImffvpJrk9MTIQkSTh48CDc3d1hYGCA9u3bIyMjQ62fyMhIWFpawsjICB9++CEmT56sNn386enrPj4+CA8Px8SJE2FmZgZra2tERESo9Zmfn4/hw4fD0tISxsbG6Ny5M3799ddnnoskSUhJScHMmTMhSRIiIiLk+O/cuSO3S01NhSRJajMFjh8/Di8vL+jr68POzg7h4eG4f/9+la4lERERERHRy2JSXkN99tlniImJwbJly3Du3DmMHTsWAwYMQFJSklq7qVOnYv78+UhOTkatWrXUvmm+fv16zJ49G3PnzkVKSgrq1auHZcuWvXDsNWvWwNDQECdOnMC8efMwc+ZM7N+/H8DjHwveffddXL9+HfHx8UhJSYGbmxvefvtt3Lp1q8L+8vLy0KxZM3zyySfIy8vD+PHjK3UN0tLS4O/vj169euHs2bPYtGkTjh49itGjR1fqeAAoKipCQUGB2kZERERERFRZnL5eA92/fx8LFizAoUOH4OnpCQCwt7fH0aNHsWLFCnh7e8ttZ8+eLe9PnjwZ7777Lh4+fAg9PT18/fXXGDZsGIYMGQIAmDZtGvbt24d79+49d3wXFxdMnz4dANC4cWN88803OHjwILp06YKEhASkpaXhxo0b0NXVBQB89dVX2L59O3766ScMHz68XH/W1taoVasWFAoFrK2tK30dvvzyS/znP//BmDFj5FgWL14Mb29vLFu2DHp6ei/sIyoqCjNmzKj0mERERERERE/ik/Ia6Pz583j48CG6dOkChUIhb2vXrkVmZqZaWxcXF/lvGxsbAMCNGzcAABkZGWjTpo1a+6f3K/Jkn2X9lvWZkpKCe/fuwdzcXC22rKyscrG9qpSUFMTGxqqN4+/vD5VKhaysrEr1MWXKFOTn58tbbm5utcZIRERERET/bnxSXgOpVCoAwK5du2Bra6tWV/Z0ukzt2rXlvyVJUjv+ybIylVlp/ck+y/oo61OlUsHGxgaJiYnljjMxMXlh32W0tLTKxVNcXKzWRqVS4aOPPkJ4eHi54+vVq1epcXR1dctdMyIiIiIiospiUl4DOTs7Q1dXFzk5OWpT1avK0dERJ0+exMCBA+Wy5OTkV4rNzc0N169fR61atdCgQYOX7sfCwgLA4/fNTU1NATxe6O3psc6dOwcHB4eXHoeIiIiIiOhVMCmvgYyMjDB+/HiMHTsWKpUKHTt2REFBAY4fPw6FQoHBgwdXqp+wsDCEhITA3d0d7du3x6ZNm3D27FnY29u/dGx+fn7w9PREYGAg5s6dC0dHR/zxxx+Ij49HYGAg3N3dK9WPg4MD7OzsEBERgcjISFy6dAnz589XazNp0iS0a9cOo0aNQkhICAwNDZGeno79+/fj66+/fulzICIiIiIiqiwm5TXUrFmzYGlpiaioKFy5cgUmJiZwc3PDp59+Wuk+goKCcOXKFYwfPx4PHz5Ev379EBwcjJMnT750XJIkIT4+HlOnTsXQoUPx559/wtraGl5eXrCysqp0P7Vr18aGDRswcuRItGzZEh4eHoiMjETfvn3lNi4uLkhKSsLUqVPRqVMnCCHQqFEj9O/f/6XjJyIiIiIiqgpJVOYlYKJK6tKlC6ytrbFu3TpNh6IRBQUFUCqVyM/Ph7GxsabDISIiIiIiDalsbsAn5fRMwcHBuHPnDrZv315hfWFhIZYvXw5/f39oa2tjw4YNOHDggPzNcSIiIiIiIno+JuX0TIsWLXruauplU80jIyNRVFQER0dHbNmyBX5+fn9jlERERERERG8uJuX0TEql8rn1+vr6OHDgwN8UjWYVFxeX+5QbERERERHRq9LSdABUdUIIzJs3D/b29tDX10fLli3x008/yfWJiYmQJAkHDx6Eu7s7DAwM0L59e2RkZKj1ExkZCUtLSxgZGeHDDz/E5MmT4erqKtcHBwcjMDBQ3vfx8UF4eDgmTpwIMzMzWFtbIyIiQq3P/Px8DB8+HJaWljA2Nkbnzp3x66+/Pvd80tLS0LlzZ+jr68Pc3BzDhw/HvXv35DotLS389ddfAIDbt29DS0tLbcG2qKgoeHp6Vuncd+7cidatW0NPTw/29vaYMWMGSkpK5HpJkrB8+XIEBATA0NAQkZGRzz0HIiIiIiKil8Gk/A302WefISYmBsuWLcO5c+cwduxYDBgwAElJSWrtpk6divnz5yM5ORm1atXC0KFD5br169dj9uzZmDt3LlJSUlCvXj0sW7bshWOvWbMGhoaGOHHiBObNm4eZM2fK75ALIfDuu+/i+vXriI+PR0pKCtzc3PD222/j1q1bFfZXWFiIrl27wtTUFKdOncKPP/6IAwcOYPTo0QCA5s2bw9zcXD63w4cPw9zcHIcPH5b7SExMLPe99eed+969ezFgwACEh4fj/PnzWLFiBWJjYzF79my1PqZPn46AgACkpaWpHf+koqIiFBQUqG1ERERERESVJuiNcu/ePaGnpyeOHz+uVj5s2DDxwQcfCCGESEhIEADEgQMH5Ppdu3YJAOLBgwdCCCHatm0rRo0apdZHhw4dRMuWLeX9wYMHi4CAAHnf29tbdOzYUe0YDw8PMWnSJCGEEAcPHhTGxsbi4cOHam0aNWokVqxYUeH5rFy5Upiamop79+6pxaqlpSWuX78uhBCiV69eYvTo0UIIIcaMGSM++eQTUadOHXHu3DlRXFwsFAqF2L17d6XPvVOnTmLOnDlqcaxbt07Y2NjI+wDEmDFjKoz5SdOnTxcAym35+fkvPJaIiIiIiP698vPzK5Ub8En5G+b8+fN4+PAhunTpAoVCIW9r165FZmamWlsXFxf5bxsbGwDAjRs3AAAZGRlo06aNWvun9yvyZJ9l/Zb1mZKSgnv37sHc3FwttqysrHKxlUlPT0fLli1haGgol3Xo0AEqlUqecu7j44PExEQAQFJSEnx9feHl5YWkpCScOnUKDx48QIcOHSp97ikpKZg5c6ZajCEhIcjLy0NhYaF8nLu7+wuvx5QpU5Cfny9vubm5LzyGiIiIiIioDBd6e8OoVCoAwK5du2Bra6tWp6urq7b/5MJkkiSpHf9kWRlRiU/WP73YmSRJcp8qlQo2NjZyAv0kExOTCvsTQpSL4+n4fHx88PHHH+Py5cv47bff0KlTJ2RmZiIpKQl37txB69atYWRk9Mw4nz53lUqFGTNmoFevXuXG1NPTk/9+8oeCZ9HV1S133YmIiIiIiCqLSfkbxtnZGbq6usjJySn3HnVVODo64uTJkxg4cKBclpyc/Eqxubm54fr166hVqxYaNGhQqWOcnZ2xZs0a3L9/X06Cjx07Bi0tLTRp0gTA/3uvPDIyEi1btoSxsTG8vb0RFRWF27dvV/k6uLm5ISMjAw4ODlU6joiIiIiIqLpx+vobxsjICOPHj8fYsWOxZs0aZGZm4syZM1iyZAnWrFlT6X7CwsLw7bffYs2aNbh06RIiIyNx9uzZZz61rgw/Pz94enoiMDAQe/fuRXZ2No4fP47PPvvsmQl/UFAQ9PT0MHjwYPz2229ISEhAWFgYBg4cCCsrKwCPn3R7eXnh+++/h4+PD4DH09MfPXqEgwcPymWVNW3aNKxduxYRERE4d+4c0tPTsWnTJnz22Wcvfe5EREREREQvg0n5G2jWrFmYNm0aoqKi4OTkBH9/f+zcuRMNGzasdB9BQUGYMmUKxo8fDzc3N2RlZSE4OFht+nZVSZKE+Ph4eHl5YejQoWjSpAnef/99ZGdnywn20wwMDLB3717cunULHh4e6NOnD95++2188803au18fX1RWloqJ+CSJKFTp04AgI4dO1YpTn9/f8TFxWH//v3w8PBAu3btsGDBAtSvX7/qJ01ERERERPQKJFGZF4mpRujSpQusra2xbt06TYfyxiooKIBSqUR+fj6MjY01HQ4REREREWlIZXMDvlNeQxUWFmL58uXw9/eHtrY2NmzYgAMHDsjfHCciIiIiIqLXj9PXa6iyqeadOnVC69atsXPnTmzZsgV+fn6aDu2lHDt2DC1atEDt2rURGBhYbf1KkoTt27dXW39ERERERERP4pPyGkpfXx8HDhzQdBjVZty4cXB1dcXu3buhUCg0HQ4REREREVGl8Ek5vTFKS0vVvrP+pMzMTHTu3BlvvfXWM7+JTkRERERE9E/DpJyqbO3atTA3N0dRUZFaee/evTFo0CB5f+fOnWjdujX09PRgb2+PGTNmoKSkRK5fsGABWrRoAUNDQ9jZ2SE0NBT37t2T62NjY2FiYoK4uDj5++xXr15VGzM7OxuSJOHmzZsYOnQoJElCbGysfOyTtm/fXu6Tby+KkYiIiIiI6HViUk5V1rdvX5SWlmLHjh1y2V9//YW4uDgMGTIEALB3714MGDAA4eHhOH/+PFasWIHY2FjMnj1bPkZLSwuLFy/Gb7/9hjVr1uDQoUOYOHGi2liFhYWIiorC6tWrce7cOVhaWqrV29nZIS8vD8bGxoiOjkZeXh769+9fqfOoTIwvUlRUhIKCArWNiIiIiIiospiUU5Xp6+vjP//5D2JiYuSy9evX46233pK/Iz579mxMnjwZgwcPhr29Pbp06YJZs2ZhxYoV8jFjxoyBr68vGjZsiM6dO2PWrFnYvHmz2ljFxcVYunQp2rdvD0dHRxgaGqrVa2trw9raGpIkQalUwtraGvr6+pU6j8rE+CJRUVFQKpXyZmdnV+ljiYiIiIiIuNAbvZSQkBB4eHjg2rVrsLW1RUxMDIKDg+Xp4SkpKTh16pTaU+fS0lI8fPgQhYWFMDAwQEJCAubMmYPz58+joKAAJSUlePjwIe7fvy8n3zo6OnBxcXkt51CZGF9kypQpGDdunLxfUFDAxJyIiIiIiCqNSTm9lFatWqFly5ZYu3Yt/P39kZaWhp07d8r1KpUKM2bMQK9evcodq6enh6tXr6J79+4YMWIEZs2aBTMzMxw9ehTDhg1DcXGx3FZfX7/ce+CVoaWlBSGEWtmT/VYmxsrQ1dWFrq5uleMjIiIiIiICmJTTK/jwww+xcOFCXLt2DX5+fmpPiN3c3JCRkQEHB4cKj01OTkZJSQnmz58PLa3Hb1E8PXX9VVhYWODu3btqT91TU1PV2rwoRiIiIiIioteNSTm9tKCgIIwfPx6rVq3C2rVr1eqmTZuG9957D3Z2dujbty+0tLRw9uxZpKWlITIyEo0aNUJJSQm+/vpr9OjRA8eOHcPy5curLba2bdvCwMAAn376KcLCwnDy5EnExsZWKUYiIiIiIqLXjQu90UszNjZG7969oVAoEBgYqFbn7++PuLg47N+/Hx4eHmjXrh0WLFiA+vXrAwBcXV2xYMECzJ07F82bN8f69esRFRVVbbGZmZnh+++/R3x8PFq0aIENGzYgIiKiSjESERERERG9bpJ4+sVboiro0qULnJycsHjxYk2H8o9QUFAApVKJ/Px8GBsbazocIiIiIiLSkMrmBpy+Ti/l1q1b2LdvHw4dOoRvvvlG0+EQERERERG9kZiU00txc3PD7du3MXfuXDg6Omo6HCIiIiIiojcSk3J6KdnZ2ZoOgYiIiIiI6I3Hhd7ob/P0d8LfJI8ePdJ0CERERERE9C/EpLyKfHx8EBYWhjFjxsDU1BRWVlZYuXIl7t+/jyFDhsDIyAiNGjXC7t275WNKS0sxbNgwNGzYEPr6+nB0dMSiRYvk+ocPH6JZs2YYPny4XJaVlQWlUolVq1a9MKbY2FiYmJhg+/btaNKkCfT09NClSxfk5uaqtVu2bBkaNWoEHR0dODo6Yt26dXLdJ598gh49esj70dHRkCQJu3btksscHR2xYsUKeT8mJgZOTk7Q09ND06ZNsXTpUrkuOzsbkiRh8+bN8PHxgZ6eHr7//vsK48/JyUFAQAAUCgWMjY3Rr18//O9//wMA5OfnQ1tbGykpKQAAIQTMzMzg4eEhH79hwwbY2Niojbt161b4+vrCwMAALVu2xM8//6w25vHjx+Hl5QV9fX3Y2dkhPDwc9+/fl+sbNGiAyMhIBAcHQ6lUIiQkpMLYi4qKUFBQoLYRERERERFVmqAq8fb2FkZGRmLWrFni4sWLYtasWUJLS0t069ZNrFy5Uly8eFGMHDlSmJubi/v37wshhHj06JGYNm2aOHnypLhy5Yr4/vvvhYGBgdi0aZPc75kzZ4SOjo7Ytm2bKCkpER06dBABAQGViikmJkbUrl1buLu7i+PHj4vk5GTRpk0b0b59e7nN1q1bRe3atcWSJUtERkaGmD9/vtDW1haHDh0SQgixY8cOoVQqRWlpqRBCiMDAQFGnTh0xYcIEIYQQeXl5AoBIT08XQgixcuVKYWNjI7Zs2SKuXLkitmzZIszMzERsbKwQQoisrCwBQDRo0EBuc+3atXKxq1Qq0apVK9GxY0eRnJwsfvnlF+Hm5ia8vb3lNm5ubuKrr74SQgiRmpoqTE1NhY6OjsjPzxdCCDF8+HDRv39/tXGbNm0q4uLiREZGhujTp4+oX7++KC4uFkIIcfbsWaFQKMTChQvFxYsXxbFjx0SrVq1EcHCwPGb9+vWFsbGx+PLLL8WlS5fEpUuXKrz206dPFwDKbWWxERERERFRzZSfn1+p3IBJeRV5e3uLjh07yvslJSXC0NBQDBw4UC4rS2B//vnnZ/YTGhoqevfurVY2b948UadOHREWFiasra3Fn3/+WamYYmJiBADxyy+/yGXp6ekCgDhx4oQQQoj27duLkJAQteP69u0runfvLoQQ4s6dO0JLS0skJycLlUolzM3NRVRUlPDw8BBCCPHDDz8IKysr+Vg7Ozvxww8/qPU3a9Ys4enpKYT4f8lxdHT0c2Pft2+f0NbWFjk5OXLZuXPnBABx8uRJIYQQ48aNE++9954QQojo6GjRp08f4ebmJnbt2iWEEKJJkyZi2bJlauOuXr26XH9lPygMHDhQDB8+XC2OI0eOCC0tLfHgwQMhxOOkPDAw8LmxCyHEw4cPRX5+vrzl5uYyKSciIiIiokon5Zy+/hJcXFzkv7W1tWFubo4WLVrIZVZWVgCAGzduyGXLly+Hu7s7LCwsoFAosGrVKuTk5Kj1+8knn8DR0RFff/01YmJiUKdOnUrHVKtWLbi7u8v7TZs2hYmJCdLT0wEA6enp6NChg9oxHTp0kOuVSiVcXV2RmJiItLQ0aGlp4aOPPsKvv/6Ku3fvIjExEd7e3gCAP//8E7m5uRg2bBgUCoW8RUZGIjMzU22MJ2OqSHp6Ouzs7GBnZyeXOTs7q8Xu4+ODI0eOQKVSISkpCT4+PvDx8UFSUhKuX7+OixcvyrGVefIelU1tL7sfKSkpiI2NVYvd398fKpUKWVlZlY4dAHR1dWFsbKy2ERERERERVRZXX38JtWvXVtuXJEmtTJIkAIBKpQIAbN68GWPHjsX8+fPh6ekJIyMjfPnllzhx4oRaPzdu3EBGRga0tbVx6dIldO3atUpxlY37rLKn64UQamU+Pj5ITEyEjo4OvL29YWpqimbNmuHYsWNITEzEmDFj1M5r1apVaNu2rVqf2traavuGhobPjfnpGCoq9/Lywt27d3H69GkcOXIEs2bNgp2dHebMmQNXV1dYWlrCyclJ7fjn3Q+VSoWPPvoI4eHh5catV69epWMnIiIiIiJ6VUzK/wZHjhxB+/btERoaKpc9/UQZAIYOHYrmzZsjJCQEw4YNw9tvvw1nZ+dKjVFSUoLk5GS0adMGAJCRkYE7d+6gadOmAAAnJyccPXoUgwYNko85fvy4WjLr4+ODb7/9FrVq1YKfnx8AwNvbGxs3blR7Gm1lZQVbW1tcuXIFQUFBVbwa6pydnZGTk4Pc3Fz5afn58+eRn58vx1b2FP+bb76BJElwdnZG3bp1cebMGcTFxZV7Sv4ibm5uOHfuHBwcHF4pdiIiIiIiolfFpPxv4ODggLVr12Lv3r1o2LAh1q1bh1OnTqFhw4ZymyVLluDnn3/G2bNnYWdnh927dyMoKAgnTpyAjo7OC8eoXbs2wsLCsHjxYtSuXRujR49Gu3bt5CR9woQJ6NevH9zc3PD2229j586d2Lp1Kw4cOCD3UfZEeufOnYiMjATwOFHv3bs3LCws1H4giIiIQHh4OIyNjdGtWzcUFRUhOTkZt2/fxrhx4yp9bfz8/ODi4oKgoCBER0ejpKQEoaGh8Pb2Vps+7uPjg0WLFuH//u//IEkSTE1N4ezsjE2bNmHx4sWVHg8AJk2ahHbt2mHUqFEICQmBoaEh0tPTsX//fnz99ddV6ouIiIiIiOhV8J3yv8GIESPQq1cv9O/fH23btsXNmzfVnppfuHABEyZMwNKlS+WnxUuWLMGdO3fw+eefV2oMAwMDTJo0Cf/5z3/g6ekJfX19bNy4Ua4PDAzEokWL8OWXX6JZs2ZYsWIFYmJi4OPjI7dRKpVo1aoVzMzM5AS8U6dOUKlU5Z5Gf/jhh1i9ejViY2PRokULeHt7IzY2Vu2HhsqQJAnbt2+HqakpvLy84OfnB3t7e2zatEmtna+vL0pLS9Xi9fb2RmlpaZWflLu4uCApKQmXLl1Cp06d0KpVK3z++efyu+dERERERER/F0kIITQdBL2a2NhYjBkzBnfu3NF0KDVeQUEBlEol8vPzuegbEREREVENVtncgE/K6R8lMTERkiS98g8M2dnZkCQJqamp1RIXERERERHR68Ck/A3QrVs3tc93PbnNmTNHbhcREQFXV1fNBVoN2rdvj7y8PCiVylfqx87ODnl5eWjevHk1RUZERERERFT9uNDbG2D16tV48OCBvP/o0SN58TczMzOYmZkhODgYERERleqvuLi43Gfd/il0dHRgbW39yv1oa2tXSz9ERERERESvE5+UP6WoqAjh4eGwtLSEnp4eOnbsiFOnTsn1rVu3xvz58+X9wMBA1KpVCwUFBQCA69evQ5IkZGRkAAAaNGiAOXPmYOjQoTAyMkK9evWwcuVKtTGvXbuG/v37w9TUFObm5ggICEB2drZcP3XqVIwfPx4//vgjvLy80L17dzg4OMDBwQFmZmYAHr9XPmPGDPz666+QJAmSJCE2NhbA48XUli9fjoCAABgaGiIyMhKlpaUYNmwYGjZsCH19fTg6OmLRokVqcQUHByMwMBBfffUVbGxsYG5ujlGjRqG4uFhus3TpUjRu3Bh6enqwsrJCnz595DofHx+EhYVhzJgxMDU1hZWVFVauXIn79+9jyJAhMDIyQqNGjbB79275mKenr1+9ehU9evSAqakpDA0N0axZM8THxwMAbt++jaCgIFhYWEBfXx+NGzdGTEwMgIqnryclJaFNmzbQ1dWFjY0NJk+ejJKSErV4w8PDMXHiRJiZmcHa2rrSP3QQERERERG9DCblT5k4cSK2bNmCNWvW4PTp03BwcIC/vz9u3boF4HHilpiYCAAQQuDIkSMwNTXF0aNHAQAJCQmwtraGo6Oj3Of8+fPh7u6OM2fOIDQ0FCNHjsSFCxcAAIWFhfD19YVCocDhw4dx9OhRKBQKdO3aFY8ePZL7OHjwoPzZrri4uHJx9+/fH5988gmaNWuGvLw85OXloX///nL99OnTERAQgLS0NAwdOhQqlQpvvfUWNm/ejPPnz2PatGn49NNPsXnzZrV+ExISkJmZiYSEBKxZswaxsbFysp+cnIzw8HDMnDkTGRkZ2LNnD7y8vNSOX7NmDerUqYOTJ08iLCwMI0eORN++fdG+fXucPn0a/v7+GDhwIAoLCyu8H6NGjUJRUREOHz6MtLQ0zJ07FwqFAgDw+eef4/z589i9ezfS09OxbNky1KlTp8J+rl27hu7du8PDwwO//vorli1bhm+//Vb+9NuT8RoaGuLEiROYN28eZs6cif3791fYJ/D4R5yCggK1jYiIiIiIqNIEye7duydq164t1q9fL5c9evRI1K1bV8ybN08IIcSOHTuEUqkUpaWlIjU1VVhYWIixY8eKCRMmCCGEGD58uOjfv798fP369cWAAQPkfZVKJSwtLcWyZcuEEEJ8++23wtHRUahUKrlNUVGR0NfXF3v37hVCCDF48GBhZWUlioqKnhv/9OnTRcuWLcuVAxBjxox54fmHhoaK3r17y/uDBw8W9evXFyUlJXJZ37595fPbsmWLMDY2FgUFBRX25+3tLTp27Cjvl5SUCENDQzFw4EC5LC8vTwAQP//8sxBCiISEBAFA3L59WwghRIsWLURERESF/ffo0UMMGTKkwrqsrCwBQJw5c0YIIcSnn35a7jovWbJEKBQKUVpaWmG8Qgjh4eEhJk2aVOEYQjy+5gDKbfn5+c88hoiIiIiI/v3y8/MrlRvwSfkTMjMzUVxcjA4dOshltWvXRps2bZCeng4A8PLywt27d3HmzBkkJSXB29sbvr6+SEpKAvB4+vXT3812cXGR/5YkCdbW1rhx4wYAICUlBZcvX4aRkZG8eJuZmRkePnyIzMxM+bgWLVrI75G/DHd393Jly5cvh7u7OywsLKBQKLBq1Srk5OSotWnWrBm0tbXlfRsbGzn2Ll26oH79+rC3t8fAgQOxfv36ck+8nzx3bW1tmJubo0WLFnKZlZUVAMh9Pi08PByRkZHo0KEDpk+fjrNnz8p1I0eOxMaNG+Hq6oqJEyfi+PHjzzz/9PR0eHp6QpIkuaxDhw64d+8efv/99wrjffp8KzJlyhTk5+fLW25u7jPbEhERERERPY1J+RPE///J9icTt7LysjKlUglXV1ckJiYiKSkJPj4+6NSpE1JTU3Hp0iVcvHgRPj4+asc/vaiaJElQqVQAAJVKhdatWyM1NVVtu3jxIv7zn//IxxgaGr7SuT19/ObNmzF27FgMHToU+/btQ2pqKoYMGaI2Zf5FsRsZGeH06dPYsGEDbGxsMG3aNLRs2VLtc2YVHf9kWdl1LevzaR9++CGuXLmCgQMHIi0tDe7u7vj6668BPF6V/urVqxgzZgz++OMPvP322xg/fnyF/Tx5D58sezKGF51vRXR1dWFsbKy2ERERERERVRaT8ic4ODhAR0dHfj8ceLxSeXJyMpycnOQyHx8fJCQk4PDhw/Dx8YGJiQmcnZ0RGRkJS0tLtbYv4ubmhkuXLsHS0lJevK1sq+pnwXR0dFBaWlqptkeOHEH79u0RGhqKVq1awcHBQe3JfGXVqlULfn5+mDdvHs6ePYvs7GwcOnSoyv08j52dHUaMGIGtW7fik08+wapVq+Q6CwsLBAcH4/vvv0d0dHS5RfTKODs74/jx43IiDgDHjx+HkZERbG1tqzVeIiIiIiKiymJS/gRDQ0OMHDkSEyZMwJ49e3D+/HmEhISgsLAQw4YNk9v5+Phgz549kCQJzs7Octn69evLTV1/kaCgINSpUwcBAQE4cuQIsrKykJSUhI8//lhtWnVlNGjQAFlZWUhNTcVff/2FoqKiZ7Z1cHBAcnIy9u7di4sXL+Lzzz9XW2W+MuLi4rB48WKkpqbi6tWrWLt2LVQqldoid69qzJgx2Lt3L7KysnD69GkcOnRI/tFj2rRp+O9//4vLly/j3LlziIuLe+YPIqGhocjNzUVYWBguXLiA//73v5g+fTrGjRsHLS3+a0BERERERJrBbOQpX3zxBXr37o2BAwfCzc0Nly9fxt69e2Fqaiq3KVth3NvbW5767O3tjdLS0ion5QYGBjh8+DDq1auHXr16wcnJCUOHDsWDBw+qPBW6d+/e6Nq1K3x9fWFhYYENGzY8s+2IESPQq1cv9O/fH23btsXNmzcRGhpapfFMTEywdetWdO7cGU5OTli+fDk2bNiAZs2aVamf5yktLcWoUaPg5OSErl27wtHREUuXLgXweGbAlClT4OLiAi8vL2hra2Pjxo0V9mNra4v4+HicPHkSLVu2xIgRIzBs2DB89tln1RYrERERERFRVUniyfm8RPRKCgoKoFQqkZ+fz/fLiYiIiIhqsMrmBnxSTkRERERERKQhTMqpRli8eDEkSUL79u3LfbaNiIiIiIhIU5iU07/e+vXrMWHCBCxevBi3bt1C7969UVxcrNbm119/xQcffAA7Ozvo6+vDyckJixYt0lDERERERERUUzApp3+dJ7+1Hh8fjxEjRuDHH39EWFgYDh8+jD/++AODBg1S+/54SkoKLCws8P333+PcuXOYOnUqpkyZgm+++UYTp0BERERERDUEk3KqsqKiIoSHh8PS0hJ6enro2LGj/Dm11q1bY/78+XLbwMBA1KpVCwUFBQCA69evQ5IkZGRkAHj8Gbc5c+Zg6NChMDIyQr169cp9a/zatWvo378/TE1NYW5ujoCAAGRnZ8v1wcHBCAwMRFRUFOrWrYsmTZoAAI4dO4bBgwdj69at6NmzJwDA0tISiYmJuHLlCsLCwuQ+hg4disWLF8Pb2xv29vYYMGAAhgwZgq1bt1b/BSQiIiIiIvr/MSmnKps4cSK2bNmCNWvW4PTp03BwcIC/vz9u3boFHx8fJCYmAgCEEDhy5AhMTU1x9OhRAEBCQgKsra3VvmU+f/58uLu748yZMwgNDcXIkSNx4cIFAEBhYSF8fX2hUChw+PBhHD16FAqFAl27dlV7In7w4EGkp6dj//79iIuLAwB06NABf/75J7p06aIWv6mpKU6cOIElS5Y89zzz8/NhZmb23DZFRUUoKChQ24iIiIiIiCqLSTlVyf3797Fs2TJ8+eWX6NatG5ydnbFq1Sro6+vj22+/hY+PD44cOQKVSoWzZ89CW1sbAwcOlBP1xMTEct9y7969O0JDQ+Hg4IBJkyahTp06cvuNGzdCS0sLq1evRosWLeDk5ISYmBjk5OTIbQDA0NAQq1evRrNmzdC8efNXPs+ff/4ZmzdvxkcfffTcdlFRUVAqlfJmZ2f3ymMTEREREVHNwaScqiQzMxPFxcXo0KGDXFa7dm20adMG6enp8PLywt27d3HmzBkkJSXB29sbvr6+SEpKAlBxUu7i4iL/LUkSrK2tcePGDQCP3/W+fPkyjIyMoFAooFAoYGZmhocPHyIzM1M+rkWLFtDR0amWczx37hwCAgIwbdq0ck/ZnzZlyhTk5+fLW25ubrXEQERERERENUMtTQdAbxYhBIDHyfPT5ZIkQalUwtXVFYmJiTh+/Dg6d+6MTp06ITU1FZcuXcLFixfh4+Ojdmzt2rXV9iVJkhdhU6lUaN26NdavX18uFgsLC/lvQ0PD6jg9nD9/Hp07d0ZISAg+++yzF7bX1dWFrq5utYxNREREREQ1D5+UU5U4ODhAR0dHfkccAIqLi5GcnAwnJycAgI+PDxISEnD48GH4+PjAxMQEzs7OiIyMhKWlpdyuMtzc3HDp0iVYWlrCwcFBbVMqldV6bufOnYOvry8GDx6M2bNnV2vfREREREREFWFSTlViaGiIkSNHYsKECdizZw/Onz+PkJAQFBYWYtiwYQAeJ+V79uyBJElwdnaWy9avX19u6vqLBAUFoU6dOggICMCRI0eQlZWFpKQkfPzxx/j999+r7bzKEvIuXbpg3LhxuH79Oq5fv44///yz2sYgIiIiIiJ6GpNyqrIvvvgCvXv3xsCBA+Hm5obLly9j7969MDU1BQB4eXkBALy9veVp7t7e3igtLa1yUm5gYIDDhw+jXr166NWrF5ycnDB06FA8ePAAxsbG1XZOP/74I/7880+sX78eNjY28ubh4VFtYxARERERET1NEmUvCRPRKysoKIBSqUR+fn61/mhARERERERvlsrmBnxSTv8KK1euhJ2dHbS0tBAdHV0tfSYmJkKSJNy5c6da+iMiIiIiInoaV1+nN15BQQFGjx6NBQsWoHfv3tW+ABwREREREdHrwqSc3hiPHj2q8FvkOTk5KC4uxrvvvgsbGxsNREZERERERPRyOH2dAABFRUUIDw+HpaUl9PT00LFjR5w6dUqub926NebPny/vBwYGolatWigoKAAAXL9+HZIkISMjAwDQoEEDzJkzB0OHDoWRkRHq1auHlStXqo157do19O/fH6ampjA3N0dAQACys7Pl+uDgYAQGBiIqKgp169ZFkyZNysUdGxuLFi1aAADs7e0hSRKys7PlY580ZswYtW+kCyEwb9482NvbQ19fHy1btsRPP/30UtePiIiIiIjoZTApJwDAxIkTsWXLFqxZswanT5+Gg4MD/P39cevWLQCPP2mWmJgI4HEye+TIEZiamsrfK09ISIC1tTUcHR3lPufPnw93d3ecOXMGoaGhGDlyJC5cuAAAKCwshK+vLxQKBQ4fPoyjR49CoVCga9euePTokdzHwYMHkZ6ejv379yMuLq5c3P3798eBAwcAACdPnkReXh7s7Owqdc6fffYZYmJisGzZMpw7dw5jx47FgAEDkJSUVOnrVlRUhIKCArWNiIiIiIiospiUE+7fv49ly5bhyy+/RLdu3eDs7IxVq1ZBX18f3377LYDHSfmRI0egUqlw9uxZaGtrY+DAgXKinpiYWO5zZ927d0doaCgcHBwwadIk1KlTR26/ceNGaGlpYfXq1WjRogWcnJwQExODnJwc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",
      "text/plain": [
       "<Figure size 1000x500 with 1 Axes>"
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    }
   ],
   "source": [
    "# If best_poly exists, use it to get the feature names corresponding to the polynomial features.\n",
    "if best_poly is not None:\n",
    "    # For scikit-learn v1.0+ use get_feature_names_out; if using an older version, use get_feature_names.\n",
    "    poly_feature_names = best_poly.get_feature_names_out(selected_features)\n",
    "    best_model.plot_feature_importance(poly_feature_names)\n",
    "else:\n",
    "    best_model.plot_feature_importance(selected_features)\n",
    "\n"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## Best MSE & R2 score"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "\n",
      "Best Model Configuration: {'Regularization': 'Polynomial', 'Learning_Rate': 0.01, 'GD_Method': 'mini', 'Use_Momentum': False, 'Initialization': 'zero', 'Degree': 2, 'CV_MSE': np.float64(0.08656958932807753), 'CV_R2': np.float64(0.8765351975465576)}\n",
      "Test MSE: 0.08720148256930516\n",
      "Test R2: 0.8760615209243247\n",
      "🏃 View run Best Model Test Evaluation at: http://localhost:5001/#/experiments/952159732461498036/runs/f7be743401864c4e873022117f85dd49\n",
      "🧪 View experiment at: http://localhost:5001/#/experiments/952159732461498036\n"
     ]
    }
   ],
   "source": [
    "\n",
    "if best_config[\"Regularization\"] == \"Polynomial\" and best_poly is not None:\n",
    "    X_test_best = best_poly.transform(X_test_scaled)\n",
    "else:\n",
    "    X_test_best = X_test_scaled\n",
    "\n",
    "y_test_pred = best_model.predict(X_test_best)\n",
    "test_mse = best_model.mse(y_test, y_test_pred)\n",
    "test_r2 = best_model.r2_score(y_test, y_test_pred)\n",
    "\n",
    "print(f\"\\nBest Model Configuration: {best_config}\")\n",
    "print(f\"Test MSE: {test_mse}\")\n",
    "print(f\"Test R2: {test_r2}\")\n",
    "\n",
    "# Log test performance in a final MLflow run\n",
    "with mlflow.start_run(run_name=\"Best Model Test Evaluation\"):\n",
    "    mlflow.log_params(best_config)\n",
    "    mlflow.log_metric(\"Test_MSE\", test_mse)\n",
    "    mlflow.log_metric(\"Test_R2\", test_r2)\n"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "### Save model and polynomial features"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Best model saved as 'best_model.pkl'.\n",
      "Best polynomial transformer saved as 'best_poly.pkl'.\n"
     ]
    }
   ],
   "source": [
    "import pickle\n",
    "\n",
    "# Save the best model.\n",
    "with open(\"best_model.pkl\", \"wb\") as file:\n",
    "    pickle.dump(best_model, file)\n",
    "print(\"Best model saved as 'best_model.pkl'.\")\n",
    "\n",
    "# Save the best polynomial transformer if it exists.\n",
    "if best_poly is not None:\n",
    "    with open(\"best_poly.pkl\", \"wb\") as file:\n",
    "        pickle.dump(best_poly, file)\n",
    "    print(\"Best polynomial transformer saved as 'best_poly.pkl'.\")\n"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "# Inference"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "### Loading the model and features"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 94,
   "metadata": {},
   "outputs": [],
   "source": [
    "import numpy as np\n",
    "import pickle\n",
    "\n",
    "# Load the scaler\n",
    "with open('scaler.pkl', 'rb') as file:\n",
    "    scaler = pickle.load(file)\n",
    "\n",
    "# Load the best model\n",
    "with open('best_model.pkl', 'rb') as file:\n",
    "    best_model = pickle.load(file)\n",
    "\n",
    "# Load the best polynomial transformer if it was used.\n",
    "try:\n",
    "    with open('best_poly.pkl', 'rb') as file:\n",
    "        best_poly = pickle.load(file)\n",
    "except FileNotFoundError:\n",
    "    best_poly = None"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "### Testing the predictions"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 95,
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Predicted Selling Price for the sample input: [380478.11017974]\n"
     ]
    }
   ],
   "source": [
    "# Define the sample input using the selected features.\n",
    "# Order: ['year', 'max_power', 'engine', 'owner', 'fuel', 'transmission']\n",
    "sample_input = np.array([[2015, 80, 1000, 2, 1, 1]])\n",
    "\n",
    "# Preprocess the sample input: apply scaling first.\n",
    "sample_input_scaled = scaler.transform(sample_input)\n",
    "\n",
    "# If the best model uses polynomial features, transform the input.\n",
    "if best_poly is not None:\n",
    "    sample_input_trans = best_poly.transform(sample_input_scaled)\n",
    "else:\n",
    "    sample_input_trans = sample_input_scaled\n",
    "\n",
    "# Run inference.\n",
    "predicted_price = best_model.predict(sample_input_trans)\n",
    "true_price=np.exp(predicted_price)\n",
    "print(\"Predicted Selling Price for the sample input:\", true_price)\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 96,
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Predicted Selling Price for the sample input: [684849.0631596]\n"
     ]
    }
   ],
   "source": [
    "sample_input_2 = np.array([[2018, 100, 1600, 1, 1, 1]])\n",
    "\n",
    "sample_input_scaled_2 = scaler.transform(sample_input_2)\n",
    "sample_input_transformed_2 = best_poly.transform(sample_input_scaled_2)\n",
    "\n",
    "predicted_price_2 = best_model.predict(sample_input_transformed_2)\n",
    "true_price_2 = np.exp(predicted_price_2)\n",
    "print(\"Predicted Selling Price for the sample input:\", true_price_2)\n"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "# Report"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "The experiment has been conducted in custom Linear Regression algorithm with the following methods:\n",
    "\n",
    "\n",
    "- **Regularization Options:** Polynomial, Lasso, Ridge, and Normal (no regularization)\n",
    "- **Momentum:** With and without momentum\n",
    "- **Gradient Descent Methods:** Stochastic, mini-batch, and full-batch\n",
    "- **Weight Initialization:** Zero and Xavier initialization\n",
    "- **Learning Rates:** 0.01, 0.001, and 0.0001\n",
    "\n",
    "MLflow was used to track all experiments, log hyperparameters and metrics, and compare model performance using cross-validation (CV) metrics (MSE and R²). \n",
    "\n",
    "\n",
    "From the results, it can be concluded that the best model is with the following parameters:\n",
    "\n",
    "- **Regularization**: Polynomial\n",
    "- **Leaarning Rate**: 0.01\n",
    "- **Gradient Descent Method**: mini-batch\n",
    "- **Use Momentum**: False\n",
    "- **Initialization**: zero\n",
    "- **Degree**: 2\n",
    "- **Mean Squared Error**: 0.08656958932807753\n",
    "- **R² Score**: 0.8765351975465576 or 87.65%\n",
    "\n",
    "\n",
    "### ML Flow Experiment Tracking\n",
    "\n",
    "\n",
    "\n",
    "![Experiment Overview](./images/MLFlow.png)\n",
    "\n",
    "![Experiment Overview](./images/BestRun.png)\n",
    "\n",
    "\n",
    "\n"
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "ML",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.11.11"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 2
}

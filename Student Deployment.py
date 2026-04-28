{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "b56b4366-a7bc-45e5-a268-2f854a40a2d8",
   "metadata": {},
   "outputs": [],
   "source": [
    "import streamlit as st"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 15,
   "id": "ed25c99c-dfa0-40b2-a3e7-146fd6620ac0",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Overwriting loan_app.py\n"
     ]
    }
   ],
   "source": [
    "%%writefile loan_app.py\n",
    "\n",
    "import pandas as pd \n",
    "import numpy as np \n",
    "import matplotlib.pyplot as plt \n",
    "import seaborn as sns\n",
    "import warnings\n",
    "import streamlit as st \n",
    "import joblib\n",
    "\n",
    "# dataframe\n",
    "\n",
    "def getInput():\n",
    "    hours_studied = st.slider('select number of hours_studied'.title() ,  min_value=1 , max_value=9 , step=1) \n",
    "    extracurricular_activities = st.selectbox('select Extracurricular_Activities'.title() , ['Yes', 'No'])\n",
    "    previous_scores = st.slider('what is your previous_scores'.title() , min_value=40 , max_value=100 , step=5)\n",
    "    sleep_hours = st.slider('what is your sleep_hours'.title() , min_value= 1, max_value= 24 , step=5)\n",
    "    sample_question_papers_practiced = st.slider('what is your sample_question_papers_practiced'.title() , min_value=1 , max_value=9, step=1)  \n",
    "    performance_index = st.slider('what is your performance_index' .title(), min_value=10.0 , max_value=100.0 , step=5.0)\n",
    "    \n",
    "    return pd.DataFrame(\n",
    "        data=[ \n",
    "         [ hours_studied, previous_scores, extracurricular_activities,\n",
    "       sleep_hours, sample_question_papers_practiced, performance_index]\n",
    "        ] , \n",
    "                 columns=['hours_studied', 'previous_scores', 'extracurricular_activities',\n",
    "       'sleep_hours', 'sample_question_papers_practiced', 'performance_index'])\n",
    "    \n",
    "test = getInput()\n",
    "st.dataframe(test)\n",
    "model = joblib.load('model.h5')\n",
    "\n",
    "st.write('Accepted' if model.predict(test) == 1 else 'Not Accepted')\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "b24495ca-a76f-4c41-ac1e-c2b324e5cb5a",
   "metadata": {},
   "outputs": [],
   "source": [
    "! streamlit run loan_app.py"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "f95f8a3f-5b11-47bc-8ed7-b76db46ede22",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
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
   "version": "3.9.19"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}

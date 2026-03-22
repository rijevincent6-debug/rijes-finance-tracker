import streamlit as st
import pandas as pd
import os
# the name of  our permanent file
DATA_FILE = 'expenses.csv'
# function to load data from the  file
def load_data():
    if os.path.exists(DATA_FILE):
        return pd.read_csv(DATA_FILE)
    else:
        return pd.DataFrame(columns=['item', 'Price', 'Category'])
    # function to save data to the file 
    def save_data(expenses):
        df = pd.DataFrame(expenses)
        df.to_csv(DATA_FILE, index=False)
        # initialize the session state with file data instead of an empty list
if 'expenses' not in st.session_state:
    st.session_state.expenses = load_data().to_dict('records')
    

# create a memory for our list if it doesn't exist yet
if 'expenses' not in st.session_state:
    st.session_state.expenses = []
# 1. page title
st.set_page_config(page_title='personal finance pro', page_icon=':money_with_wings:', layout='wide')
st.title('Personal Finance Pro :money_with_wings:')
# 2. sidebar for adding new expenses
st.sidebar.header('Add New Expense')
item_name = st.sidebar.text_input('what did you buy?')
item_price = st.sidebar.number_input('how much did it cost?', min_value=0.0, step=0.01)
item_category = st.sidebar.selectbox('category', ['food', 'transportation', 'entertainment', 'utilities', 'other'])
# 3. add expense button
add_button = st.sidebar.button('add to list')
if add_button:
    if item_name != "":
        # save the data as a small dictionary
        new_entry = {'item': item_name, 'Price': item_price, 'Category': item_category}
        st.session_state.expenses.append(new_entry)
        st.success(f'added {item_name}!')
    else:
        st.sidebar.error('please enter an item name.')
st.subheader('your expense summary')
if st.session_state.expenses:
    # create a table from the list of expenses
    expense_table = st.session_state.expenses
    st.table(expense_table)
    # calculate total expenses
    total_expenses = sum(expense['Price'] for expense in st.session_state.expenses)
    st.metric(label='total spent so far', value=f'${total_expenses:.2f}')
else:
    st.info('no expenses added yet. use the sidebar to add your first expense!')

                     
                     
                     






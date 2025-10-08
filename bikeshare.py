"""Bikeshare data exploration CLI.

This module loads bikeshare datasets for selected U.S. cities and
interactively computes summary statistics based on user-provided filters
(city, month, day of week). It also supports optionally displaying raw
data in 5-row chunks on demand.

Datasets expected in the working directory:
- chicago.csv
- new_york_city.csv
- washington.csv

Run the program with: `python bikeshare.py` and follow the prompts.
"""

import time
import pandas as pd
import numpy as np

CITY_DATA = { 'chicago': 'chicago.csv',
              'new york city': 'new_york_city.csv',
              'washington': 'washington.csv' }
<<<<<<< HEAD
cities = ['chicago', 'new york city', 'washington']
months = ['january', 'february', 'march','april', 'may', 'june',
          'july', 'august', 'september','october', 'november', 'december','all']
dayofweek = ['monday', 'tuesday', 'wednesday', 
    'thursday', 'friday', 'saturday', 'sunday','all']
||||||| daa6afa
=======
cities = ['chicago', 'new york city', 'washington']
months = ['january', 'february', 'march','april', 'may', 'june',
          'july', 'august', 'september','october', 'november', 'december','all']
dayofweek = ['monday', 'tuesday', 'wednesday', 
    'thursday', 'friday', 'saturday', 'sunday','all']

# Map month numbers (1-12) to month names for display
MONTHS_NUM_TO_NAME = [
    '', 'january', 'february', 'march', 'april', 'may', 'june',
    'july', 'august', 'september', 'october', 'november', 'december'
]
>>>>>>> refactoring

def get_filters():
    """Prompt the user for filters (city, month, day).

    Returns:
        city (str): City to analyze. One of `chicago`, `new york city`, `washington`.
        month (str): Month name or `all` to skip filtering.
        day (str): Day of week name or `all` to skip filtering.
    """
    print('Hello! Let\'s explore some US bikeshare data!')
    # TO DO: get user input for city (chicago, new york city, washington). HINT: Use a while loop to handle invalid inputs

    while True:
        city = input('Enter the name of a city (chicago, new york city, washington): ').lower()
        if city not in cities:
            print('Invalid city. Please try again.')
        else:
            print(f'You chose: {city}')
            break

    # TO DO: get user input for month (all, january, february, ... , june)
    while True:
        month = input('Enter the month (all, january, february, ... , june): ').lower()
        if month not in months:
            print('Invalid month. Please try again.')
        else:
            print(f'You chose: {month}')
            break

    # TO DO: get user input for day of week (all, monday, tuesday, ... sunday)
    while True:
        day = input('Enter the day of week (all, monday, tuesday, ... sunday): ').lower()
        if day not in dayofweek:
            print('Invalid day. Please try again.')
        else:
            print(f'You chose: {day}')
            break
    print('-'*40)
    return city, month, day


def load_data(city, month, day):
    """Load and optionally filter city data by month and day.

    Args:
        city (str): City to analyze.
        month (str): Month name or `all` for no month filter.
        day (str): Day of week name or `all` for no day filter.

    Returns:
        pd.DataFrame: City data filtered by the requested dimensions.
    """
    # load data file into a dataframe
    df = pd.read_csv(CITY_DATA[city])
    # convert the Start Time column to datetime
    df['Start Time'] = pd.to_datetime(df['Start Time'])
    # extract month and day of week from Start Time to create new columns
    df['month'] = df['Start Time'].dt.month
    df['day_of_week'] = df['Start Time'].dt.day_name()
    
    #filter by month if applicable
    if month != 'all':
        # use the index of the months list to get the corresponding int
        month = months.index(month) + 1
        # filter by month to create the new dataframe
        df = df[df['month'] == month]
    
    if day != 'all':
        # filter by day of week to create the new dataframe
        df = df[df['day_of_week'] == day.title()]

    return df


def time_stats(df):
    """Display statistics on the most frequent times of travel.

    Args:
        df (pd.DataFrame): Pre-filtered dataset with `month` and `day_of_week` columns.
    """

    print('\nCalculating The Most Frequent Times of Travel...\n')
    start_time = time.time()

<<<<<<< HEAD
    # TO DO: display the most common month
    print(f"The most common month: {months[df['month'].mode()[0]]}")
||||||| daa6afa
    # display the most common month
=======
    # TO DO: display the most common month (map number -> name without off-by-one)
    most_common_month_num = int(df['month'].mode()[0])
    print(f"The most common month: {MONTHS_NUM_TO_NAME[most_common_month_num]}")
>>>>>>> refactoring

    # TO DO: display the most common day of week
    print(f"The most common day of week: {df['day_of_week'].mode()[0]}")

<<<<<<< HEAD
    # TO DO: display the most common start hour
    df['start_hour'] = df['Start Time'].dt.hour
    print(f"The most common start hour: {df['start_hour'].mode()[0]}")
||||||| daa6afa
    # display the most common day of week


    # display the most common start hour

=======
    # TO DO: display the most common start hour (avoid mutating df)
    start_hour_series = df['Start Time'].dt.hour
    print(f"The most common start hour: {int(start_hour_series.mode()[0])}")
>>>>>>> refactoring

    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def station_stats(df):
    """Display statistics on the most popular stations and trip.

    Args:
        df (pd.DataFrame): Pre-filtered dataset containing station columns.
    """

    print('\nCalculating The Most Popular Stations and Trip...\n')
    start_time = time.time()

    # TO DO: display most commonly used start station
    print(f"Most commonly used start station: {df['Start Station'].mode()[0]}")

    # TO DO: display most commonly used end station
    print(f"Most commonly used end station: {df['End Station'].mode()[0]}")

    # TO DO: display most frequent combination of start station and end station trip (avoid mutating df)
    combination_trip = (df['Start Station'] + ' - ' + df['End Station']).mode()[0]
    print(f"Most frequent combination of start station and end station trip: \n {combination_trip}")

    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def trip_duration_stats(df):
    """Display statistics on total and average trip duration.

    Args:
        df (pd.DataFrame): Pre-filtered dataset with `Trip Duration` column.
    """

    print('\nCalculating Trip Duration...\n')
    start_time = time.time()

    # TO DO: display total travel time
    print(f"Total travel time: {df['Trip Duration'].sum()}")

    # TO DO: display mean travel time
    print(f"Mean travel time: {df['Trip Duration'].mean()}")


    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def user_stats(df):
    """Display statistics on bikeshare users.

    Args:
        df (pd.DataFrame): Pre-filtered dataset possibly containing `User Type`, `Gender`, `Birth Year`.
    """

    print('\nCalculating User Stats...\n')
    start_time = time.time()

    # TO DO: Display counts of user types
    print(f"Counst of User Types: \n {df['User Type'].value_counts()}")

    # TO DO: Display counts of gender
    if 'Gender' in df:
        print(f"Counts of gender: \n {df['Gender'].value_counts()}")
    else:
        print("Gender information not available in this city.")
    

    # TO DO: Display earliest, most recent, and most common year of birth
    if 'Birth Year' in df:
        print(f"Most recent year of birth: {df['Birth Year'].min()}")
        print(f"Earliest year of birth: {df['Birth Year'].max()}")
        print(f"Most common year of birth: {df['Birth Year'].mode()[0]}")
    else: 
        print("Birth year information not available in this city.")

    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)
    
def display_raw_data(df):
    """Interactively display raw data in 5-row chunks on request.

    Args:
        df (pd.DataFrame): Dataset to paginate and display.
    """
    index = 0
    step = 5

    while True:
        #request = input("\nWould you like to see next raw data? Yes, No\n").lower()
        request = input("\nWould you lke to see the raw data? Yes, No\n").lower()

        if request == "yes":
            print(df.iloc[index:index+step])
            index += step
            
            if index >= len(df):
                print("There is no more data to show")
                break
        elif request == "no":
            print("Ok, finishing displaying data.")
            break
        else:
            print("Invalid response. Enter 'yes' or 'no'.")
        

def main():
    while True:
        city, month, day = get_filters()
        df = load_data(city, month, day)

        time_stats(df)
        station_stats(df)
        trip_duration_stats(df)
        user_stats(df)
        display_raw_data(df)
        

        restart = input('\nWould you like to restart? Enter yes or no.\n')
        if restart.lower() != 'yes':
            break


if __name__ == "__main__":
	main()

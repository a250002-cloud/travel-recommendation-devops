import pandas as pd
import numpy as np
import os

def generate_sample_dataset():
    data = {
        'Place_Name': [
            'Taj Mahal', 'Goa Beaches', 'Munnar', 'Jaipur City', 'Leh Ladakh', 
            'Varanasi', 'Ranthambore', 'Shimla', 'Andaman Islands', 'Mysore Palace',
            'Gokarna', 'Pondicherry', 'Kovalam', 'Manali', 'Ooty',
            'Coorg', 'Darjeeling', 'Alleppey', 'Hampi', 'Jaisalmer',
            'Kaziranga', 'Haridwar', 'Rishikesh', 'Khajuraho', 'Ajanta Caves',
            'Ellora Caves', 'Mahabalipuram', 'Madurai Meenakshi', 'Amritsar Golden Temple', 'Udaipur City'
        ],
        'State': [
            'Uttar Pradesh', 'Goa', 'Kerala', 'Rajasthan', 'Ladakh', 
            'Uttar Pradesh', 'Rajasthan', 'Himachal Pradesh', 'Andaman and Nicobar', 'Karnataka',
            'Karnataka', 'Puducherry', 'Kerala', 'Himachal Pradesh', 'Tamil Nadu',
            'Karnataka', 'West Bengal', 'Kerala', 'Karnataka', 'Rajasthan',
            'Assam', 'Uttarakhand', 'Uttarakhand', 'Madhya Pradesh', 'Maharashtra',
            'Maharashtra', 'Tamil Nadu', 'Tamil Nadu', 'Punjab', 'Rajasthan'
        ],
        'Category': [
            'Historical', 'Beach', 'Hill Station', 'Historical', 'Adventure',
            'Religious', 'Wildlife', 'Hill Station', 'Beach', 'Historical',
            'Beach', 'Beach', 'Beach', 'Hill Station', 'Hill Station',
            'Hill Station', 'Hill Station', 'Family Trip', 'Historical', 'Historical',
            'Wildlife', 'Religious', 'Religious', 'Historical', 'Historical',
            'Historical', 'Historical', 'Religious', 'Religious', 'Historical'
        ],
        'Description': [
            'The Taj Mahal is an ivory-white marble mausoleum on the south bank of the Yamuna river.',
            'Goa is famous for its beaches, ranging from popular stretches at Baga and Palolem to those in laid-back fishing villages.',
            'Munnar is a town in the Western Ghats mountain range in Indias Kerala state.',
            'Jaipur is the capital of Indias Rajasthan state. It evokes the royal family that once ruled the region.',
            'Leh is the joint capital and largest city of the region of Ladakh in India.',
            'Varanasi is a city on the banks of the Ganges in Uttar Pradesh, India, 320 kilometres south-east of the state capital, Lucknow.',
            'Ranthambore National Park is a vast wildlife reserve near the town of Sawai Madhopur in Rajasthan, northern India.',
            'Shimla is the capital of the northern Indian state of Himachal Pradesh, in the Himalayan foothills.',
            'The Andaman Islands are an Indian archipelago in the Bay of Bengal.',
            'The Palace of Mysore is a historical palace and a royal residence at Mysore in the Indian State of Karnataka.',
            'Gokarna is a small temple town on the western coast of India in the Kumta taluk of Uttara Kannada district.',
            'Puducherry, also known as Pondicherry, is a union territory of India. It was formed out of four territories of former French India.',
            'Kovalam is an internationally renowned beach with three adjacent crescent beaches.',
            'Manali is a high-altitude Himalayan resort town in Indias northern Himachal Pradesh state.',
            'Ooty, also known as Udhagamandalam, is a hill station in the state of Tamil Nadu, in southern India.',
            'Coorg, also known as Kodagu, is a rural district in the southwest Indian state of Karnataka.',
            'Darjeeling is a town in Indias West Bengal state, in the Himalayan foothills.',
            'Alleppey (or Alappuzha) is a city on the Laccadive Sea in the southern Indian state of Kerala.',
            'Hampi is an ancient village in the south Indian state of Karnataka. It’s dotted with numerous ruined temple complexes.',
            'Jaisalmer is a former medieval trading center and a princely state in the western Indian state of Rajasthan.',
            'Kaziranga National Park is a protected area in the northeast Indian state of Assam.',
            'Haridwar is an ancient city and important Hindu pilgrimage site in North Indias Uttarakhand state.',
            'Rishikesh is a city in Indias northern state of Uttarakhand, in the Himalayan foothills beside the Ganges River.',
            'The Khajuraho Group of Monuments is a group of Hindu temples and Jain temples in Chhatarpur district, Madhya Pradesh.',
            'The Ajanta Caves are 30 rock-cut Buddhist cave monuments which date from the 2nd century BCE to about 480 CE.',
            'Ellora is a UNESCO World Heritage Site located in the Aurangabad district of Maharashtra, India.',
            'Mahabalipuram is a town on a strip of land between the Bay of Bengal and the Great Salt Lake.',
            'Madurai Meenakshi Amman Temple is a historic Hindu temple located on the southern bank of the Vaigai River.',
            'The Golden Temple, also known as Harmandir Sahib, is a gurdwara located in the city of Amritsar, Punjab, India.',
            'Udaipur, formerly the capital of the Mewar Kingdom, is a city in the western Indian state of Rajasthan.'
        ],
        'Rating': [4.8, 4.5, 4.6, 4.4, 4.9, 4.3, 4.7, 4.5, 4.8, 4.6, 4.4, 4.5, 4.4, 4.6, 4.5, 4.6, 4.7, 4.6, 4.8, 4.5, 4.7, 4.4, 4.6, 4.7, 4.8, 4.8, 4.5, 4.7, 4.9, 4.7],
        'Estimated_Budget': [5000, 15000, 10000, 8000, 25000, 4000, 12000, 9000, 30000, 6000, 8000, 10000, 12000, 15000, 10000, 12000, 12000, 15000, 7000, 10000, 15000, 4000, 6000, 8000, 7000, 7000, 8000, 5000, 3000, 12000],
        'Best_Season': ['Winter', 'Winter', 'Winter', 'Winter', 'Summer', 'Winter', 'Winter', 'Summer', 'Winter', 'Winter', 'Winter', 'Winter', 'Winter', 'Summer', 'Summer', 'Monsoon', 'Summer', 'Winter', 'Winter', 'Winter', 'Winter', 'Summer', 'Summer', 'Winter', 'Winter', 'Winter', 'Winter', 'Winter', 'Winter', 'Winter'],
        'Duration_Days': [2, 5, 3, 3, 7, 3, 3, 4, 6, 2, 4, 3, 4, 5, 3, 3, 4, 3, 3, 4, 3, 2, 3, 3, 2, 2, 2, 2, 2, 4],
        'Popularity': [100, 95, 90, 85, 80, 75, 70, 88, 92, 80, 78, 82, 75, 90, 85, 80, 88, 85, 70, 75, 65, 80, 85, 60, 65, 65, 70, 75, 95, 88],
        'Image_URL': [
            'https://images.unsplash.com/photo-1564507592333-c60657451dd0',
            'https://images.unsplash.com/photo-1512343879784-a960bf40e7f2',
            'https://images.unsplash.com/photo-1593693397690-362cb9666fc2',
            'https://images.unsplash.com/photo-1599661046289-e31897846e41',
            'https://images.unsplash.com/photo-1581791534721-e599df4417f7',
            'https://images.unsplash.com/photo-1561361513-2d000a50f0dc',
            'https://images.unsplash.com/photo-1583212292454-1fe6229603b7',
            'https://images.unsplash.com/photo-1597079910443-60c43fc4f729',
            'https://images.unsplash.com/photo-1589135410994-2d47a85d33c3',
            'https://images.unsplash.com/photo-1590733440260-3294326993a0',
            'https://images.unsplash.com/photo-1588095249858-393f5c3f438b',
            'https://images.unsplash.com/photo-1582512390368-6086884073c6',
            'https://images.unsplash.com/photo-1602216056096-3c40cc0c9944',
            'https://images.unsplash.com/photo-1591263584129-7dd96ca0fce1',
            'https://images.unsplash.com/photo-1572246527234-bb0d031c2df5',
            'https://images.unsplash.com/photo-1600100397608-f010e423b971',
            'https://images.unsplash.com/photo-1544460430-d44998993881',
            'https://images.unsplash.com/photo-1593181629936-11c609b8db9b',
            'https://images.unsplash.com/photo-1584102003050-25e98f7e531c',
            'https://images.unsplash.com/photo-1605142859862-978be7eba909',
            'https://images.unsplash.com/photo-1594731802111-0700269795b6',
            'https://images.unsplash.com/photo-1542310503-2c319f7fd1f3',
            'https://images.unsplash.com/photo-1598977123418-454555018a4c',
            'https://images.unsplash.com/photo-1608958435020-e8a7109ba809',
            'https://images.unsplash.com/photo-1616486788371-62d930495c44',
            'https://images.unsplash.com/photo-1616486788371-62d930495c44',
            'https://images.unsplash.com/photo-1580977259146-632060c3d2ec',
            'https://images.unsplash.com/photo-1582510003544-4d00b7f74220',
            'https://images.unsplash.com/photo-1514222139-b576bbdceafb',
            'https://images.unsplash.com/photo-1590050752117-238cb0fb12b1'
        ]
    }
    df = pd.DataFrame(data)
    os.makedirs('travel_recommendation_system/dataset', exist_ok=True)
    df.to_csv('travel_recommendation_system/dataset/indian_tourism.csv', index=False)
    print("Sample dataset created at travel_recommendation_system/dataset/indian_tourism.csv")

if __name__ == "__main__":
    generate_sample_dataset()

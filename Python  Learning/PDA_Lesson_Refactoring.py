# """ Refactoring Code with Converting the average daily temperatures
#     for several planets from Kelvin to Farenheit --- Version 0
# """
# # refactoring code includes encapsulating the logic in functions
# # so that it can be reused and tested easily without
# # having to run the entire script

# # we will show the step by step process of refactoring the code

# # Initialize temperatures for various planets

# mercury = 440
# venus = 737
# mars = 210

# # Compuote temperature in Farenheit
# mercury_result = (mercury - 273.15) * 9 / 5 + 32
# venus_result = (venus - 273.15) * 9 / 5 + 32
# mars_result = (mars - 273.15) * 9 / 5 + 32

# # Print
# print("The daily average temperature on Mercury is", mercury_result, "F")
# print("The daily average temperature on Venus is", venus_result, "F")
# print("The daily average temperature on Mars is", mars_result, "F")

# # time to refactor the code
# MERCURY_KELVIN = 440
# VENUS_KELVIN = 737
# MARS_KELVIN = 210

# def kelvin_to_celsius(temp_kelvin):
#     """Given a floating point temperature temp in Kelvin,
#         return the corresponding temperature in Celsius
#         """
#     return temp_kelvin - 275.15


# def kelvin_to_farenheit(temp_kelvin):
#     """Given a floating point temperature temp in Kelvin,
#         return the temperature in Farenheit
#     """
#     temp_celsius = kelvin_to_celsius(temp_kelvin)
#     return temp_celsius * 9 / 5 + 32

# def print_temp_farenheit(planet, temp_farenheit):
#     """
#     Print out the average daily temps in Farenheit
#     """
#     print("The daily average temperature on", planet, "is", temp_farenheit, "Farenheight")


# # refactoring even more
# # we can encapsulate the logic in a function
# def compute_and_print_temperatures():
#     """
#     Compute the temperatures for three planets in Farenheit
#     """
#     mercury_farenheit = kelvin_to_farenheit(MERCURY_KELVIN)
#     venus_farenheit = kelvin_to_farenheit(VENUS_KELVIN)
#     mars_farenheit = kelvin_to_farenheit(MARS_KELVIN)
    
#     print_temp_farenheit("Mercury", mercury_farenheit)
#     print_temp_farenheit("Venus", venus_farenheit)
#     print_temp_farenheit("Mars", mars_farenheit)

# compute_and_print_temperatures()

# Refactoring even more

planet_temps = {}

def compute_and_print_all_temps():
    """compute the temps but iterating through dicts"""
    planet1 =input("Select a planet to view temperature: Mercury, Mars, or Venus").lower
    if planet1 == "mercury" or "mars" or "venus":
        planet_temps[planet1]
    elif planet1 != "mercury" or "mars" or "venus":
        print("Invalid Input. Please try again.")
       
    # take the planet names and the temperatures and sort them 
    # into dicts that contain the planets and their appropriate
    # temps in kelvin and then print then reprint in farenheit
    
   

compute_and_print_all_temps("mercury", "venus", "mars")
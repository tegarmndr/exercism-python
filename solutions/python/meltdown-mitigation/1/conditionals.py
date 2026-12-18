"""Functions to prevent a nuclear meltdown."""


def is_criticality_balanced(temperature: int | float, neutrons_emitted: int | float):
    """Verify criticality is balanced.

    Parameters:
        temperature (int or float): The temperature value in kelvin.
        neutrons_emitted (int or float): The number of neutrons emitted per second.

    Returns:
        bool: Is criticality balanced?

    Note:
        A reactor is said to be balanced in criticality if it satisfies the following conditions:
            - The temperature is less than 800 K.
            - The number of neutrons emitted per second is greater than 500.
            - The product of temperature and neutrons emitted per second is less than 500000.

    """

    if temperature >= 800:
        return False
        
    if neutrons_emitted <= 500:
        return False
        
    if temperature * neutrons_emitted >= 500000:
        return False

    return True


def reactor_efficiency(voltage: int | float, current: int | float, theoretical_max_power: int | float):
    """Assess reactor efficiency zone.

    Parameters:
        voltage (int or float): Voltage value.
        current (int or float): Current value.
        theoretical_max_power (int or float): The power level that corresponds to a 100% efficiency.

    Returns:
        str: One of ('green', 'orange', 'red', or 'black').

    Note:
        Efficiency can be grouped into 4 bands:
            1. green -> efficiency of 80% or more,
            2. orange -> efficiency of less than 80% but at least 60%,
            3. red -> efficiency below 60%, but still 30% or more,
            4. black ->  less than 30% efficient.

        The percentage value is calculated as
        (generated power/ theoretical max power)*100
        where generated power = voltage * current
    """
    
    GENERATED_POWER = voltage * current
    PERCENTAGE_VALUE = (GENERATED_POWER / theoretical_max_power) * 100
    
    if PERCENTAGE_VALUE >= 80/100 * 100:
        return str("green")
        
    if PERCENTAGE_VALUE < 80/100 * 100 and PERCENTAGE_VALUE >= 60/100 * 100:
        return str("orange")
        
    if PERCENTAGE_VALUE < 60/100 * 100 and PERCENTAGE_VALUE >= 30/100 * 100:
        return str("red")
        
    if PERCENTAGE_VALUE < 30/100 * 100:
        return str("black")


def fail_safe(temperature: int | float, neutrons_produced_per_second: int | float, threshold: int | float):
    """Assess and return status code for the reactor.

    Parameters:
        temperature (int or float): The value of the temperature in kelvin.
        neutrons_produced_per_second (int or float): The neutron flux.
        threshold (int or float): The threshold for the category.

    Returns:
        str: One of ('LOW', 'NORMAL', 'DANGER').

    Note:
        1. 'LOW' -> `temperature * neutrons per second` < 90% of `threshold`
        2. 'NORMAL' -> `temperature * neutrons per second` +/- 10% of `threshold`
        3. 'DANGER' -> `temperature * neutrons per second` is not in the above-stated ranges
    """

    reactor_percentage = temperature * neutrons_produced_per_second

    if reactor_percentage < (threshold * 90/100):
        return str("LOW")
        
    if reactor_percentage >= (threshold * 90/100) and reactor_percentage <= (threshold * 110/100):
        return str("NORMAL")
        
    return str("DANGER")
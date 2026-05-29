# Bayesian Network Example
# Burglary -> Alarm <- Earthquake -> JohnCalls

from pgmpy.models import DiscreteBayesianNetwork
from pgmpy.factors.discrete import TabularCPD
from pgmpy.inference import VariableElimination

# Create Bayesian Network Structure
model = DiscreteBayesianNetwork([
    ('Burglary', 'Alarm'),
    ('Earthquake', 'Alarm'),
    ('Alarm', 'JohnCalls')
])

# Define Conditional Probability Tables (CPDs)

cpd_burglary = TabularCPD(
    variable='Burglary',
    variable_card=2,
    values=[[0.999], [0.001]]
)

cpd_earthquake = TabularCPD(
    variable='Earthquake',
    variable_card=2,
    values=[[0.998], [0.002]]
)

cpd_alarm = TabularCPD(
    variable='Alarm',
    variable_card=2,
    values=[
        [0.95, 0.94, 0.29, 0.001],
        [0.05, 0.06, 0.71, 0.999]
    ],
    evidence=['Burglary', 'Earthquake'],
    evidence_card=[2, 2]
)

cpd_john = TabularCPD(
    variable='JohnCalls',
    variable_card=2,
    values=[
        [0.90, 0.05],
        [0.10, 0.95]
    ],
    evidence=['Alarm'],
    evidence_card=[2]
)

# Add CPDs to model
model.add_cpds(
    cpd_burglary,
    cpd_earthquake,
    cpd_alarm,
    cpd_john
)

# Verify model
print("Model Valid:", model.check_model())

# Inference
inference = VariableElimination(model)

# Query probability of Alarm
result = inference.query(variables=['Alarm'])

print("\nProbability of Alarm:")
print(result)

# Query Burglary given John calls
result2 = inference.query(
    variables=['Burglary'],
    evidence={'JohnCalls': 1}
)

print("\nProbability of Burglary given JohnCalls:")
print(result2)
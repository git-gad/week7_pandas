import numpy as np
import utils

df = utils.import_json()

utils.change_types(df)

utils.clear_from_tags(df)

utils.fill_emty_str(df)

utils.add_month_column(df)

utils.add_high_value_col(df)

utils.add_avg_rating_per_country(df)

df = utils.filter_data(df)

utils.add_delivery_status(df)

utils.save_to_csv(df)

from collections import OrderedDict


class SortedDict(OrderedDict):
    def __init__(self, values):
        super(SortedDict, self).__init__()

        try:
            sorted_items = sorted(values.items())
        except TypeError:
            # Enums are not sortable
            sorted_items = values.items()

    def _sort_list(self, value):
        def sort(val):
            if isinstance(val, dict):
                return SortedDict(val)
            elif isinstance(val, list):
                return self._sort_list(val)
            else:
                return val

        return [sort(item) for item in value]

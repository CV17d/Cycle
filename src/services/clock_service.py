from datetime import datetime, timedelta
import pytz
from src.models.cdll import CircularDoublyLinkedList

class ClockService:
    def __init__(self):
        self.seconds_cdll = self._create_list(60)
        self.minutes_cdll = self._create_list(60)
        self.hours_cdll = self._create_list(12, start=1)

    def _create_list(self, count, start=0):
        cdll = CircularDoublyLinkedList()
        for i in range(start, start + count):
            cdll.insert_at_end(i if start == 0 else (i-1)%12 + 1)
        # Fix for hours to be 1-12
        if start == 1:
            cdll = CircularDoublyLinkedList()
            for i in range(1, 13):
                cdll.insert_at_end(i)
        else:
            cdll = CircularDoublyLinkedList()
            for i in range(60):
                cdll.insert_at_end(i)
        return cdll

    def get_time_data(self, tz_name, offset_minutes=0, is_smooth=False):
        tz = pytz.timezone(tz_name)
        now = datetime.now(tz) + timedelta(minutes=offset_minutes)
        
        # Seconds
        sec_node = self.seconds_cdll.find_node(now.second)
        # Smooth: add fractional seconds
        sec_angle = (sec_node.data * 6) - 90
        if is_smooth:
            sec_angle += (now.microsecond / 1000000) * 6
            
        # Minutes
        min_node = self.minutes_cdll.find_node(now.minute)
        min_angle = (min_node.data * 6) + (now.second * 0.1) - 90
        if is_smooth:
            min_angle += (now.microsecond / 1000000) * 0.1
        
        # Hours
        hour_12 = now.hour % 12
        if hour_12 == 0: hour_12 = 12
        hour_node = self.hours_cdll.find_node(hour_12)
        hour_angle = ((hour_node.data % 12) * 30) + (now.minute * 0.5) - 90
        
        return {
            "hour_angle": hour_angle,
            "min_angle": min_angle,
            "sec_angle": sec_angle,
            "current_time": now,
            "nodes": {
                "seconds": {"prev": sec_node.prev.data, "curr": sec_node.data, "next": sec_node.next.data},
                "minutes": {"prev": min_node.prev.data, "curr": min_node.data, "next": min_node.next.data},
                "hours": {"prev": hour_node.prev.data, "curr": hour_node.data, "next": hour_node.next.data},
            }
        }

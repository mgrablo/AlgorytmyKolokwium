class LinkedList:
    def __init__(this):
        this.first = None
    def AddFirst(this, data):
        this.first = {
            'data': data,
            'next': this.first
        }
    def RemoveFirst(this):
        oldNode = this.first
        if oldNode is None:
            return None
        this.first = oldNode['next']
        return oldNode['data']
    def AddLast(this, data):
        """todo"""
        if this.first is None:
            this.first = {
                'data': data,
                'next': None,
            }
            return

        last = this.first
        while last['next'] is not None:
            last = last['next']
        last['next'] = {
            'data': data,
            'next': None
        }

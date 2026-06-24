
# Compatibility patch for older forks
class WebhooksGcodeMove:
    def __init__(self, config):
        self.printer = config.get_printer()
        self.gcode = self.printer.lookup_object('gcode')
    def get_status(self, eventtime):
        return self.gcode.get_status(eventtime)

def load_object(config):
    return WebhooksGcodeMove(config)

# Compatibility patch for older forks
class WebhooksGcodeMove:
    def __init__(self, config):
        self.printer = config.get_printer()
        self.gcode = self.printer.lookup_object('gcode')
    def get_status(self, eventtime):
        return self.gcode.get_status(eventtime)

def load_object(config):
    return WebhooksGcodeMove(config)

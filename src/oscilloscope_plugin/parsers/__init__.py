from nomad.config.models.plugins import ParserEntryPoint
from pydantic import Field
import re


class NewParserEntryPoint(ParserEntryPoint):
    parameter: int = Field(0, description='Custom configuration parameter')

    def load(self):
        from oscilloscope_plugin.parsers.parser import OscilloscopeParser

<<<<<<< ours
        return OscilloscopeParser(**self.dict())
=======
        return NewParser(**self.model_dump())
>>>>>>> theirs


parser_entry_point = NewParserEntryPoint(
    name='NewParser',
    description='New parser entry point configuration.',
<<<<<<< ours
    mainfile_name_re='^.*\.oscilloscope\.txt$',
=======
    mainfile_name_re=r'.*\.newmainfilename',
>>>>>>> theirs
)


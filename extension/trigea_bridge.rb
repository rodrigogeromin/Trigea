require 'sketchup.rb'
require 'extensions.rb'
unless file_loaded?(__FILE__)
  ext = SketchupExtension.new('TrigeA Bridge', 'trigea_bridge/main')
  ext.version = '0.0.1'
  ext.creator = 'TrigeA'
  ext.description = 'Local authenticated MCP bridge'
  Sketchup.register_extension(ext, true)
  file_loaded(__FILE__)
end

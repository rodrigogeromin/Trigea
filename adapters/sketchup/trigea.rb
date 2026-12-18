require 'sketchup.rb'
require 'json'
module TrigeA
  def self.import
    path = UI.openpanel('TrigeA: importar JSON', '', 'JSON|*.json||')
    return unless path
    model = Sketchup.active_model
    started = false
    begin
      data = JSON.parse(File.read(path))
      raise 'Schema/unidade inválidos' unless data.is_a?(Hash) && data['schema_version'] == 1 && data['unit'] == 'mm'
      parts = data['parts']
      raise 'Peças inválidas' unless parts.is_a?(Array) && (1..1000).include?(parts.length)
      ids = []
      parts.each do |p|
        raise 'ID inválido' unless p.is_a?(Hash) && p['id'].is_a?(String) && p['id'].match?(/\A[A-Za-z0-9_-]{1,64}\z/) && !ids.include?(p['id'])
        ids << p['id']
        %w[origin size].each do |k|
          v = p[k]
          raise 'Dimensão inválida' unless v.is_a?(Array) && v.length == 3 && v.all? { |n| n.is_a?(Numeric) && n.finite? && n.abs <= 1000000 && (k != 'size' || n >= 1) }
        end
      end
      model.start_operation('TrigeA Import', true)
      started = true
      root = model.entities.add_group
      root.name = 'TrigeA Import'
      report = []
      parts.each do |p|
        x,y,z = p['origin'].map { |n| n.mm }
        w,d,h = p['size'].map { |n| n.mm }
        g = root.entities.add_group
        g.name = p['id']
        g.set_attribute('TrigeA', 'id', p['id'])
        face = g.entities.add_face([[x,y,z],[x+w,y,z],[x+w,y+d,z],[x,y+d,z]])
        raise 'Falha na face' unless face
        face.reverse! if face.normal.z < 0
        face.pushpull(h)
        b = g.bounds
        actual = [b.width,b.height,b.depth].map { |n| n.to_mm }
        raise 'Dimensão divergente' unless actual.zip(p['size']).all? { |a,e| (a-e).abs < 0.01 }
        report << {'id'=>p['id'], 'size_mm'=>actual}
      end
      model.commit_operation
      started = false
      UI.messagebox("TrigeA: #{report.length} peças criadas. Salve o modelo SKP manualmente.")
      output = UI.savepanel('Salvar relatório TrigeA', '', 'trigea-report.json')
      File.write(output, JSON.pretty_generate({'status'=>'geometry_created','parts'=>report})) if output
    rescue StandardError => e
      model.abort_operation if started
      UI.messagebox("TrigeA: #{e.message}")
    end
  end
  unless file_loaded?(__FILE__)
    UI.menu('Extensions').add_item('TrigeA: importar JSON') { TrigeA.import }
    file_loaded(__FILE__)
  end
end

require 'sketchup.rb'
require 'json'
require 'net/http'
module TrigeABridge
  def self.post(path, data)
    uri = URI("http://127.0.0.1:8765#{path}")
    req = Net::HTTP::Post.new(uri)
    req['Authorization'] = "Bearer #{@token}"
    req['Content-Type'] = 'application/json'
    req.body = JSON.generate(data)
    http = Net::HTTP.new(uri.host, uri.port, nil)
    http.open_timeout = 0.3
    http.read_timeout = 0.5
    res = http.request(req)
    raise "HTTP #{res.code}" unless res.code == '200'
    JSON.parse(res.body)
  end
  def self.describe(e)
    b = e.bounds
    {'id'=>e.persistent_id, 'type'=>e.typename, 'name'=>(e.respond_to?(:name) ? e.name : ''), 'size_mm'=>[b.width,b.height,b.depth].map(&:to_mm)}
  end
  def self.vector(v, positive=false)
    raise 'Invalid vector' unless v.is_a?(Array) && v.length == 3 && v.all? { |n| n.is_a?(Numeric) && n.finite? && n.abs <= 1000000 && (!positive || n >= 1) }
    v.map(&:mm)
  end
  def self.execute(job)
    m = Sketchup.active_model
    case job['op']
    when 'model_info'
      return {'guid'=>m.guid,'title'=>m.title,'version'=>Sketchup.version,'entities'=>m.entities.length}
    when 'selection'
      return {'entities'=>m.selection.to_a.first(200).map { |e| describe(e) }}
    when 'entities'
      return {'entities'=>m.entities.to_a.first(200).map { |e| describe(e) },'truncated'=>m.entities.length > 200}
    end
    raise 'Model changed; inspect again' unless job['model_guid'] == m.guid
    raise 'Exit component editing first' unless m.active_path.nil?
    raise 'Unsupported operation' unless %w[create_boxes create_component resize_box].include?(job['op'])
    return {'status'=>'rejected'} unless UI.messagebox("TrigeA: authorize #{job['op']} in #{m.title}?\n#{JSON.generate(job.reject { |k,_| k == 'id' })[0,1800]}", MB_YESNO) == IDYES
    raise 'Model changed' unless Sketchup.active_model == m && job['model_guid'] == m.guid
    m.start_operation('TrigeA', true)
    begin
      if job['op'] == 'resize_box'
        e = m.find_entity_by_persistent_id(job['persistent_id'])
        raise 'Only TrigeA root-level boxes can be resized' unless e.is_a?(Sketchup::Group) && m.entities.to_a.include?(e) && e.get_attribute('TrigeA','box') == true
        target = vector(job['size'], true)
        b = e.bounds
        old = [b.width,b.height,b.depth]
        raise 'Degenerate box' unless old.all? { |n| n > 0 }
        e.transform!(Geom::Transformation.scaling(b.min, *target.zip(old).map { |a,c| a.to_f/c.to_f }))
        result = [describe(e)]
      else
        parts = job['parts']
        raise 'Invalid parts' unless parts.is_a?(Array) && (1..1000).include?(parts.length)
        ids = []
        root = job['op'] == 'create_component' ? m.definitions.add('TrigeA Furniture') : nil
        entities = root ? root.entities : m.entities
        result = parts.map do |p|
          id = p['id']
          raise 'Invalid ID' unless id.is_a?(String) && id.match?(/\A[A-Za-z0-9_-]{1,64}\z/) && !ids.include?(id)
          ids << id
          x,y,z = vector(p['origin'])
          w,d,h = vector(p['size'], true)
          g = entities.add_group
          g.name = id
          g.set_attribute('TrigeA','box',true)
          face = g.entities.add_face([[x,y,z],[x+w,y,z],[x+w,y+d,z],[x,y+d,z]])
          raise 'Face creation failed' unless face
          face.reverse! if face.normal.z < 0
          face.pushpull(h)
          info = describe(g)
          raise 'Dimension mismatch' unless info['size_mm'].zip(p['size']).all? { |a,b| (a-b).abs < 0.01 }
          info
        end
        if root
          instance = m.entities.add_instance(root, Geom::Transformation.new)
          result = [describe(instance)]
        end
      end
      m.commit_operation
      {'status'=>'ok','entities'=>result}
    rescue StandardError
      m.abort_operation
      raise
    end
  end
  def self.tick
    return if @busy
    @busy = true
    begin
      job = post('/poll', {})
      if job['id']
        begin
          result = execute(job)
        rescue StandardError => e
          result = {'status'=>'error','message'=>e.message}
        end
        puts "TrigeA #{job['id']}: #{result['status'] || 'read'}"
        post('/result', {'id'=>job['id'],'result'=>result})
      end
    rescue StandardError => e
      puts "TrigeA bridge: #{e.message}" unless @last_error == e.message
      @last_error = e.message
    ensure
      @busy = false
    end
  end
  def self.start
    return if @timer
    values = UI.inputbox(['Token local'], [''], 'TrigeA')
    return unless values && values[0].length >= 32
    @token = values[0]
    @timer = UI.start_timer(1.0,true) { tick }
  end
  def self.stop
    UI.stop_timer(@timer) if @timer
    @timer = nil
    @token = nil
  end
  unless file_loaded?(__FILE__)
    menu = UI.menu('Extensions').add_submenu('TrigeA Bridge')
    menu.add_item('Connect') { start }
    menu.add_item('Disconnect') { stop }
    file_loaded(__FILE__)
  end
end

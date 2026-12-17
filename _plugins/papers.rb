require 'bibtex'
class Papers < Jekyll::Generator
  def generate(site)
    papers = BibTeX.open(site.in_source_dir('_bibliography/papers.bib')).entries.values.map do |entry|
      h = entry.fields.transform_keys(&:to_s).transform_values(&:to_s)
      h.merge('id'=>entry.key,'kind'=>{'article'=>'Journal','inproceedings'=>'Conference','incollection'=>'Book chapter','unpublished'=>'Preprint'}.fetch(entry.type.to_s,'Preprint'),'bib'=>entry.to_s,'venue'=>h['journal'] || h['booktitle'] || h['archiveprefix'])
    end
    site.data['papers'] = papers.sort_by{|p| [-p.fetch('year').to_i,p['title']]}
    papers.each do |p|
      raise 'Invalid key' unless p['id'].match?(/\A[\w.-]+\z/)
      page = Jekyll::PageWithoutAFile.new(site,site.source,"publications/#{p['id']}",'index.html')
      page.data={'title'=>p['title'],'paper'=>p,'layout'=>'default'}
      page.content='{% include record.html p=page.paper %}'
      site.pages << page
    end
  end
end

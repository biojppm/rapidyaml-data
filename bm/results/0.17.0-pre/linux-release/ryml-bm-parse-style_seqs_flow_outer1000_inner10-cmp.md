## parse benchmark: style_seqs_flow_outer1000_inner10

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-style_seqs_flow_outer1000_inner10-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-style_seqs_flow_outer1000_inner10-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: style_seqs_flow_outer1000_inner10

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-style_seqs_flow_outer1000_inner10-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-style_seqs_flow_outer1000_inner10-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_seqs_flow_outer1000_inner10: MB/s](./ryml-bm-parse-style_seqs_flow_outer1000_inner10-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-style_seqs_flow_outer1000_inner10-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_seqs_flow_outer1000_inner10: CPU time](./ryml-bm-parse-style_seqs_flow_outer1000_inner10-cmp-cpu_time_ms.png)](./ryml-bm-parse-style_seqs_flow_outer1000_inner10-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                       parse benchmark: style_seqs_flow_outer1000_inner10                       |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  123.41 |  32.36x | 3135.54% |          0.35 |       0.03x |     -96.91% |
| ryml.ievt_noresize  |  136.65 |  35.83x | 3482.65% |          0.31 |       0.03x |     -97.21% |
| ryml.tree           |  109.88 |  28.81x | 2780.76% |          0.39 |       0.03x |     -96.53% |
| libyaml_arena       |   27.49 |   7.21x |  620.71% |          1.56 |       0.14x |     -86.12% |
| libyaml_arena_reuse |   30.20 |   7.92x |  691.78% |          1.42 |       0.13x |     -87.37% |
| libfyaml_arena      |   15.93 |   4.18x |  317.67% |          2.69 |       0.24x |     -76.06% |
| yamlcpp_arena       |    3.81 |   1.00x |    0.00% |         11.25 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```


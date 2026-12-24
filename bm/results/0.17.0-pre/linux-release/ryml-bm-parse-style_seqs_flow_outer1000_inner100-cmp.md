## parse benchmark: style_seqs_flow_outer1000_inner100

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-style_seqs_flow_outer1000_inner100-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-style_seqs_flow_outer1000_inner100-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: style_seqs_flow_outer1000_inner100

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-style_seqs_flow_outer1000_inner100-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-style_seqs_flow_outer1000_inner100-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_seqs_flow_outer1000_inner100: MB/s](./ryml-bm-parse-style_seqs_flow_outer1000_inner100-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-style_seqs_flow_outer1000_inner100-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_seqs_flow_outer1000_inner100: CPU time](./ryml-bm-parse-style_seqs_flow_outer1000_inner100-cmp-cpu_time_ms.png)](./ryml-bm-parse-style_seqs_flow_outer1000_inner100-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                      parse benchmark: style_seqs_flow_outer1000_inner100                       |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  139.07 |  38.06x | 3705.66% |          2.83 |       0.03x |     -97.37% |
| ryml.ievt_noresize  |  152.57 |  41.75x | 4075.08% |          2.58 |       0.02x |     -97.60% |
| ryml.tree           |  118.34 |  32.38x | 3138.41% |          3.32 |       0.03x |     -96.91% |
| libyaml_arena       |   23.89 |   6.54x |  553.78% |         16.45 |       0.15x |     -84.70% |
| libyaml_arena_reuse |   26.90 |   7.36x |  636.02% |         14.61 |       0.14x |     -86.41% |
| libfyaml_arena      |   16.56 |   4.53x |  353.18% |         23.73 |       0.22x |     -77.93% |
| yamlcpp_arena       |    3.65 |   1.00x |    0.00% |        107.54 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```


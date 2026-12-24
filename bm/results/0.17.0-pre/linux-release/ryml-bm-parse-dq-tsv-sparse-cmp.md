## parse benchmark: dq-tsv-sparse

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-dq-tsv-sparse-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-dq-tsv-sparse-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: dq-tsv-sparse

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-dq-tsv-sparse-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-dq-tsv-sparse-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-dq-tsv-sparse: MB/s](./ryml-bm-parse-dq-tsv-sparse-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-dq-tsv-sparse-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-dq-tsv-sparse: CPU time](./ryml-bm-parse-dq-tsv-sparse-cmp-cpu_time_ms.png)](./ryml-bm-parse-dq-tsv-sparse-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                 parse benchmark: dq-tsv-sparse                                 |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  198.16 |   7.27x |  627.36% |         11.08 |       0.14x |     -86.25% |
| ryml.ievt_noresize  |  201.62 |   7.40x |  640.08% |         10.89 |       0.14x |     -86.49% |
| ryml.tree           |  198.62 |   7.29x |  629.04% |         11.05 |       0.14x |     -86.28% |
| libyaml_arena       |  170.16 |   6.25x |  524.57% |         12.90 |       0.16x |     -83.99% |
| libyaml_arena_reuse |  171.55 |   6.30x |  529.67% |         12.79 |       0.16x |     -84.12% |
| libfyaml_arena      |   24.95 |   0.92x |   -8.42% |         87.97 |       1.09x |       9.19% |
| yamlcpp_arena       |   27.24 |   1.00x |    0.00% |         80.56 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```


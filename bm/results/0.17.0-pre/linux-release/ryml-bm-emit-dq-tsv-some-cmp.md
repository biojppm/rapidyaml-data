## emit benchmark: dq-tsv-some

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-dq-tsv-some-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-dq-tsv-some-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: dq-tsv-some

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-dq-tsv-some-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-dq-tsv-some-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-dq-tsv-some: MB/s](./ryml-bm-emit-dq-tsv-some-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-dq-tsv-some-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-dq-tsv-some: CPU time](./ryml-bm-emit-dq-tsv-some-cmp-cpu_time_ms.png)](./ryml-bm-emit-dq-tsv-some-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                                 emit benchmark: dq-tsv-some                                  |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  491.85 |   7.12x |  611.81% |          5.36 |       0.14x |     -85.95% |
| ryml.tree         |  484.15 |   7.01x |  600.68% |          5.45 |       0.14x |     -85.73% |
| fyaml_str_reserve |   38.73 |   0.56x |  -43.95% |         68.08 |       1.78x |      78.40% |
| fyaml_str         |   38.23 |   0.55x |  -44.68% |         68.98 |       1.81x |      80.76% |
| fyaml_ostream     |   40.02 |   0.58x |  -42.08% |         65.89 |       1.73x |      72.65% |
| yamlcpp_          |   69.10 |   1.00x |    0.00% |         38.16 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```

